// Global state
let config = {};
let currentFileId = null;
let currentFile = null;

// Initialize app
document.addEventListener('DOMContentLoaded', async () => {
    await loadConfig();
    setupEventListeners();
});

// Load configuration from Python
async function loadConfig() {
    try {
        const data = await eel.get_initial_config()();
        if (data.success) {
            config = data.config;
            populateDropdowns();
        } else {
            showError('Failed to load configuration');
        }
    } catch (error) {
        console.error('Error loading config:', error);
        showError('Failed to load configuration');
    }
}

// Populate all dropdowns with config data
function populateDropdowns() {
    // Populate materials
    const materialSelect = document.getElementById('material');
    materialSelect.innerHTML = '<option value="">Select material...</option>';
    for (const [key, mat] of Object.entries(config.materials || {})) {
        const option = document.createElement('option');
        option.value = key;
        option.textContent = `${mat.name} - ₹${mat.price_per_kg}/kg`;
        if (key === 'pla') option.selected = true;
        materialSelect.appendChild(option);
    }

    // Populate printers
    const printerSelect = document.getElementById('printer');
    printerSelect.innerHTML = '<option value="">Select printer...</option>';
    for (const [key, printer] of Object.entries(config.printers || {})) {
        const option = document.createElement('option');
        option.value = key;
        option.textContent = `${printer.name} (${printer.bed_size_mm[0]}x${printer.bed_size_mm[1]}x${printer.bed_size_mm[2]}mm)`;
        if (key === 'prusa_mk3s') option.selected = true;
        printerSelect.appendChild(option);
    }

    // Populate quality
    const qualitySelect = document.getElementById('quality');
    qualitySelect.innerHTML = '<option value="">Select quality...</option>';
    for (const [key, qual] of Object.entries(config.print_qualities || {})) {
        const option = document.createElement('option');
        option.value = key;
        option.textContent = `${qual.name} (${qual.layer_height}mm)`;
        if (key === 'standard') option.selected = true;
        qualitySelect.appendChild(option);
    }

    // Populate post-processing
    const ppSelect = document.getElementById('postProcessing');
    ppSelect.innerHTML = '<option value="">None</option>';
    for (const [key, pp] of Object.entries(config.post_processing || {})) {
        const option = document.createElement('option');
        option.value = key;
        option.textContent = `${pp.name} (+₹${pp.price})`;
        ppSelect.appendChild(option);
    }

    // Trigger initial updates
    printerSelect.dispatchEvent(new Event('change'));
    materialSelect.dispatchEvent(new Event('change'));
    qualitySelect.dispatchEvent(new Event('change'));
}

// Setup event listeners
function setupEventListeners() {
    const dropzone = document.getElementById('dropzone');
    const fileInput = document.getElementById('fileInput');
    const printer = document.getElementById('printer');
    const material = document.getElementById('material');
    const quality = document.getElementById('quality');
    const infill = document.getElementById('infill');
    const calculateBtn = document.getElementById('calculateBtn');

    // File upload
    dropzone.addEventListener('click', () => fileInput.click());
    fileInput.addEventListener('change', handleFileUpload);

    // Printer selection
    printer.addEventListener('change', () => {
        const prn = config.printers?.[printer.value];
        if (prn) {
            document.getElementById('printerDesc').textContent =
                `Nozzle: ${prn.nozzle_diameter_mm}mm, Max Speed: ${prn.max_print_speed_mm_s}mm/s`;
        } else {
            document.getElementById('printerDesc').textContent = '';
        }
        updateCalculateButton();
    });

    // Material selection
    material.addEventListener('change', () => {
        const mat = config.materials?.[material.value];
        if (mat) {
            document.getElementById('materialDesc').textContent =
                `Density: ${mat.density_g_cm3} g/cm³, Temp: ${mat.extruder_temp}°C/${mat.bed_temp}°C`;
        } else {
            document.getElementById('materialDesc').textContent = '';
        }
        updateCalculateButton();
    });

    // Quality selection
    quality.addEventListener('change', () => {
        const qual = config.print_qualities?.[quality.value];
        if (qual) {
            const descriptions = {
                'draft': 'Layer height: 0.3mm - Fast printing, lower detail',
                'standard': 'Layer height: 0.2mm - Balanced quality & speed',
                'fine': 'Layer height: 0.15mm - High detail, slower',
                'ultra_fine': 'Layer height: 0.1mm - Maximum detail, very slow'
            };
            document.getElementById('qualityDesc').textContent =
                descriptions[quality.value] || `Layer height: ${qual.layer_height}mm`;
        } else {
            document.getElementById('qualityDesc').textContent = '';
        }
        updateCalculateButton();
    });

    // Infill slider
    infill.addEventListener('input', () => {
        const val = parseInt(infill.value);
        document.getElementById('infillValue').textContent = val + '%';

        let strength = '';
        if (val < 15) strength = '(Decorative only)';
        else if (val < 25) strength = '(Light)';
        else if (val < 40) strength = '(Moderate)';
        else if (val < 60) strength = '(Strong)';
        else if (val < 80) strength = '(Very Strong)';
        else strength = '(Maximum Strength)';

        document.getElementById('infillStrength').textContent = strength;
    });

    // Calculate button
    calculateBtn.addEventListener('click', processFile);
}

// Handle file upload
async function handleFileUpload(e) {
    const file = e.target.files[0];
    if (!file) return;

    if (!file.name.toLowerCase().endsWith('.stl')) {
        showError('Please upload an STL file');
        return;
    }

    currentFile = file;

    // Show file info with size
    const fileSizeMB = (file.size / (1024 * 1024)).toFixed(2);
    const fileNameDiv = document.getElementById('fileName');
    const fileNameText = document.getElementById('fileNameText');
    const uploadSpinner = document.getElementById('uploadSpinner');
    const fileIcon = document.getElementById('fileIcon');

    // Show uploading state
    fileNameText.textContent = `Uploading: ${file.name} (${fileSizeMB} MB)...`;
    fileNameText.className = 'flex-1 text-orange-600 font-medium';
    fileNameDiv.classList.remove('hidden');
    uploadSpinner.classList.remove('hidden');

    // Disable button while uploading
    const btn = document.getElementById('calculateBtn');
    const btnText = document.getElementById('btnText');
    btn.disabled = true;
    btnText.textContent = 'Uploading file...';

    // Convert file to base64 and save via Eel
    const reader = new FileReader();
    reader.onload = async function(event) {
        const base64Data = event.target.result;
        try {
            const result = await eel.save_uploaded_file(base64Data, file.name)();

            // Hide spinner
            uploadSpinner.classList.add('hidden');

            if (result.success) {
                currentFileId = result.file_id;

                // Update UI to show upload complete
                fileNameText.textContent = `✓ Ready: ${file.name} (${fileSizeMB} MB)`;
                fileNameText.className = 'flex-1 text-green-600 font-medium';

                updateCalculateButton();
            } else {
                showError(result.error || 'Failed to save file');
                fileNameText.textContent = `✗ Failed: ${file.name}`;
                fileNameText.className = 'flex-1 text-red-600 font-medium';
            }
        } catch (error) {
            uploadSpinner.classList.add('hidden');
            console.error('Error saving file:', error);
            showError('Failed to save file');
            fileNameText.textContent = `✗ Error: ${file.name}`;
            fileNameText.className = 'flex-1 text-red-600 font-medium';
        }
    };
    reader.readAsDataURL(file);
}

// Update calculate button state
function updateCalculateButton() {
    const btn = document.getElementById('calculateBtn');
    const btnText = document.getElementById('btnText');
    const hasFile = currentFileId !== null;
    const hasPrinter = document.getElementById('printer').value !== '';
    const hasMaterial = document.getElementById('material').value !== '';
    const hasQuality = document.getElementById('quality').value !== '';

    if (!hasFile) {
        btn.disabled = true;
        btnText.textContent = 'Upload STL file to calculate';
    } else if (!hasPrinter || !hasMaterial || !hasQuality) {
        btn.disabled = true;
        btnText.textContent = 'Please select printer, material, and quality';
    } else {
        btn.disabled = false;
        btnText.textContent = 'Calculate Quote';
    }
}

// Process the file and calculate quote
async function processFile() {
    if (!currentFileId) {
        showError('Please upload a file first');
        return;
    }

    showCalculating();
    hideError();
    document.getElementById('quoteResult').classList.add('hidden');

    try {
        // Step 1: Analyze STL file
        const analyzeResult = await eel.analyze_stl_file(
            currentFileId,
            document.getElementById('material').value,
            document.getElementById('quality').value,
            parseInt(document.getElementById('infill').value),
            document.getElementById('support').checked,
            document.getElementById('printer').value
        )();

        if (!analyzeResult.success) {
            throw new Error(analyzeResult.error || 'Failed to analyze STL file');
        }

        const sliceData = analyzeResult.data;

        // Step 2: Calculate quote
        const postProcessingValue = document.getElementById('postProcessing').value;
        const quoteData = {
            material: document.getElementById('material').value,
            quality: document.getElementById('quality').value,
            printer: document.getElementById('printer').value,
            infill_density: parseInt(document.getElementById('infill').value),
            quantity: parseInt(document.getElementById('quantity').value),
            filament_weight_g: sliceData.filament_weight_g,
            print_time_hours: sliceData.estimated_time_hours,
            post_processing: postProcessingValue ? [postProcessingValue] : []
        };

        const quoteResult = await eel.calculate_quote(quoteData)();

        if (!quoteResult.success) {
            throw new Error(quoteResult.error || 'Failed to calculate quote');
        }

        // Display results
        displayQuote(quoteResult.quote, sliceData);

    } catch (error) {
        console.error('Error processing file:', error);
        showError(error.message || 'Processing failed');
    } finally {
        hideCalculating();
    }
}

// Display quote results
function displayQuote(quote, sliceData) {
    const b = quote.breakdown;
    const currency = quote.currency_symbol || '₹';

    // Print details
    document.getElementById('detailWeight').textContent = sliceData.filament_weight_g + 'g';
    document.getElementById('detailTime').textContent = sliceData.estimated_time_hours + 'h';
    document.getElementById('detailMaterial').textContent = quote.print_details.material_name;
    document.getElementById('detailPrinter').textContent = quote.print_details.printer_name;

    // Price breakdown
    if (b.pricing_mode === 'per_gram') {
        // Simple per-gram pricing
        document.getElementById('priceMaterial').textContent = `${currency}${b.material_cost_per_unit}`;
        document.getElementById('electricityRow').style.display = 'none';
        document.getElementById('depreciationRow').style.display = 'none';
        document.getElementById('otherCostsRow').style.display = 'none';
        document.getElementById('baseCostRow').style.display = 'none';
    } else {
        // Custom pricing
        document.getElementById('priceMaterial').textContent = `${currency}${b.material_cost_per_unit}`;
        document.getElementById('priceElectricity').textContent = `${currency}${b.electricity_cost_per_unit}`;
        document.getElementById('priceDepreciation').textContent = `${currency}${b.depreciation_cost_per_unit}`;
        document.getElementById('priceOther').textContent = `${currency}${b.other_costs_per_unit}`;
        document.getElementById('priceBase').textContent = `${currency}${b.base_cost_per_unit}`;
        document.getElementById('electricityRow').style.display = 'flex';
        document.getElementById('depreciationRow').style.display = 'flex';
        document.getElementById('otherCostsRow').style.display = 'flex';
        document.getElementById('baseCostRow').style.display = 'flex';
    }

    document.getElementById('priceSubtotal').textContent = `${currency}${b.subtotal_all_units}`;

    // Post-processing
    if (b.post_processing_cost_total > 0) {
        document.getElementById('pricePostProcessing').textContent = `${currency}${b.post_processing_cost_total}`;
        document.getElementById('postProcessingRow').classList.remove('hidden');
    } else {
        document.getElementById('postProcessingRow').classList.add('hidden');
    }

    // GST and total
    document.getElementById('gstRate').textContent = b.gst_rate_percent;
    document.getElementById('priceGst').textContent = `${currency}${b.gst_amount}`;
    document.getElementById('priceTotal').textContent = `${currency}${b.total_price}`;

    // Show result
    document.getElementById('quoteResult').classList.remove('hidden');
}

// UI helpers
function showCalculating() {
    document.getElementById('btnText').classList.add('hidden');
    document.getElementById('btnSpinner').classList.remove('hidden');
    document.getElementById('calculateBtn').disabled = true;
}

function hideCalculating() {
    document.getElementById('btnText').classList.remove('hidden');
    document.getElementById('btnSpinner').classList.add('hidden');
    updateCalculateButton();
}

function showError(message) {
    const errorDiv = document.getElementById('errorMessage');
    document.getElementById('errorText').textContent = message;
    errorDiv.classList.remove('hidden');
}

function hideError() {
    document.getElementById('errorMessage').classList.add('hidden');
}

function openSettings() {
    alert('Settings panel coming soon! Edit config.json file to change settings.');
}
