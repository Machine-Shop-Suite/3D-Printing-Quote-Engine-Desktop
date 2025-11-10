# Machine Shop Suite - Desktop Edition

**Complete Offline 3D Printing Quote Calculator**

A standalone desktop application for calculating accurate 3D printing quotes. No internet connection required!

---

## Features

- **100% Offline** - Works completely offline after installation
- **Easy to Use** - Simple desktop application with modern UI
- **STL File Processing** - Upload and analyze STL files
- **Accurate Quotes** - Real-time pricing with detailed cost breakdown
- **Multiple Materials** - Support for PLA, ABS, PETG, TPU, Nylon
- **Configurable** - Customize materials, pricing, printers, and more
- **Bundled Slicer** - Includes PrusaSlicer for STL analysis

---

## Quick Start

### For End Users (Running the Built Application)

1. **Download** the application package
2. **Extract** to any folder on your computer
3. **Setup PrusaSlicer** (one-time setup):
   - Download PrusaSlicer from https://www.prusa3d.com/page/prusaslicer_424/
   - Copy `prusa-slicer-console.exe` to the `slicer` folder
4. **Run** `MachineShopSuite.exe`

That's it! The application will open in a window.

---

## Building From Source

### Prerequisites

- **Python 3.11 or higher**
- **Windows OS** (for building Windows executable)
- **Git** (optional, for cloning)

### Build Steps

1. **Clone or download** this repository

2. **Run the build script**:
   ```batch
   build.bat
   ```

3. **Wait** for the build process to complete (2-5 minutes)

4. **Find your application** in:
   ```
   dist\MachineShopSuite\
   ```

5. **Setup PrusaSlicer**:
   - Download from https://www.prusa3d.com/page/prusaslicer_424/
   - Copy `prusa-slicer-console.exe` to `dist\MachineShopSuite\slicer\`

### Build Script Details

The `build.bat` script performs these steps automatically:
- Checks Python installation
- Installs required dependencies
- Cleans previous builds
- Builds executable using PyInstaller
- Copies configuration files
- Creates slicer folder with instructions

---

## Directory Structure

After building, your application will have this structure:

```
MachineShopSuite/
│
├── MachineShopSuite.exe     # Main application (double-click to run)
├── config.json               # Configuration file (edit to customize)
│
├── web/                      # UI files (HTML, CSS, JS)
│   ├── index.html
│   └── js/
│       └── app.js
│
├── slicer/                   # PrusaSlicer location
│   ├── prusa-slicer-console.exe  # Place PrusaSlicer here
│   └── README.txt                 # Setup instructions
│
├── logs/                     # Application logs
│   └── desktop_app.log
│
└── [Other DLLs and dependencies]
```

---

## Configuration

### Editing Settings

1. **Close** the application if running
2. **Open** `config.json` in a text editor
3. **Edit** the settings (see below)
4. **Save** the file
5. **Restart** the application

### Configuration Options

#### Materials

Add or modify materials:

```json
{
  "materials": {
    "pla": {
      "name": "PLA (Polylactic Acid)",
      "price_per_kg": 800,
      "per_gram_price": 1.0,
      "density_g_cm3": 1.24,
      "bed_temp": 55,
      "extruder_temp": 215,
      "colors": ["White", "Black", "Red"]
    }
  }
}
```

#### Pricing Mode

Choose between two pricing modes:

**Per-Gram Pricing** (Simple):
```json
{
  "pricing": {
    "pricing_mode": "per_gram",
    "gst_rate": 0.18,
    "currency": "INR",
    "currency_symbol": "₹"
  }
}
```

**Custom Pricing** (Detailed):
```json
{
  "pricing": {
    "pricing_mode": "custom",
    "base_cost": 150,
    "electricity_rate_per_kwh": 7,
    "printer_power_watts": 1000,
    "depreciation_per_hour": 50,
    "other_costs_per_print": 20,
    "gst_rate": 0.18,
    "currency": "INR",
    "currency_symbol": "₹"
  }
}
```

#### Printers

Add your printers:

```json
{
  "printers": {
    "prusa_mk3s": {
      "name": "Prusa i3 MK3S+",
      "bed_size_mm": [250, 210, 210],
      "nozzle_diameter_mm": 0.4,
      "max_print_speed_mm_s": 200,
      "markup_multiplier": 1.3,
      "enabled": true
    }
  }
}
```

#### Post-Processing

Add finishing services:

```json
{
  "post_processing": {
    "sanding": {
      "name": "Sanding & Smoothing",
      "description": "Manual sanding for smooth surface finish",
      "price": 500,
      "enabled": true
    }
  }
}
```

---

## PrusaSlicer Setup

### Why PrusaSlicer?

PrusaSlicer is used to analyze STL files and calculate:
- Filament usage (weight and length)
- Estimated print time
- Required material based on settings

### Installation Methods

#### Method 1: Bundled Installation (Recommended)

1. Download PrusaSlicer for Windows
2. Extract the archive
3. Find `prusa-slicer-console.exe`
4. Copy it to: `MachineShopSuite\slicer\prusa-slicer-console.exe`

#### Method 2: Use Existing Installation

If you already have PrusaSlicer installed:

1. Open `config.json`
2. Find the `slicer` section
3. Update the path:

```json
{
  "slicer": {
    "path": "C:\\Program Files\\Prusa3D\\PrusaSlicer\\prusa-slicer-console.exe",
    "timeout_seconds": 300
  }
}
```

### Download PrusaSlicer

**Official Website**: https://www.prusa3d.com/page/prusaslicer_424/

**Direct Download**: Look for "PrusaSlicer for Windows" portable version

---

## Usage Guide

### Basic Workflow

1. **Launch** the application
2. **Click** "Upload STL" and select your 3D model
3. **Select** printer, material, and quality settings
4. **Adjust** infill density (5-100%)
5. **Set** quantity
6. **Click** "Calculate Quote"
7. **View** detailed pricing breakdown

### Understanding the Quote

The quote breakdown shows:

- **Material Cost** - Based on filament weight
- **Electricity Cost** - Power consumption during print
- **Depreciation** - Machine wear and tear
- **Other Costs** - Maintenance, facility, etc.
- **Base Cost** - Setup and handling
- **Subtotal** - Total before markup
- **Markup** - Profit margin (printer-specific)
- **Post-Processing** - Optional finishing services
- **GST** - Tax calculation
- **Total Price** - Final quote

---

## Troubleshooting

### Application Won't Start

**Problem**: Double-clicking the .exe does nothing

**Solutions**:
- Check if Windows Defender blocked the file (Right-click → Properties → Unblock)
- Run as Administrator
- Check `logs/desktop_app.log` for errors

### "PrusaSlicer not found" Error

**Problem**: Error message about missing PrusaSlicer

**Solutions**:
- Ensure `prusa-slicer-console.exe` is in the `slicer` folder
- Check the path in `config.json` is correct
- Download PrusaSlicer if not installed

### STL File Upload Fails

**Problem**: File won't upload or process

**Solutions**:
- Ensure file is a valid STL format
- Check file size (max 100MB by default)
- Try exporting STL from your 3D software again

### Incorrect Pricing

**Problem**: Quote seems wrong

**Solutions**:
- Verify material `price_per_kg` in `config.json`
- Check if `pricing_mode` is set correctly
- Ensure `gst_rate` matches your requirements

### Application Crashes

**Problem**: Application closes unexpectedly

**Solutions**:
- Check `logs/desktop_app.log` for error messages
- Ensure `config.json` is valid JSON format
- Try deleting `config.json` to regenerate defaults

---

## Advanced Configuration

### File Size Limits

Increase the maximum STL file size:

```json
{
  "file_settings": {
    "max_file_size_mb": 200,
    "allowed_extensions": ["stl"],
    "upload_timeout_seconds": 600
  }
}
```

### Slicer Timeout

For large files, increase timeout:

```json
{
  "slicer": {
    "path": "slicer/prusa-slicer-console.exe",
    "timeout_seconds": 600
  }
}
```

### Multi-Currency Support

Change currency:

```json
{
  "pricing": {
    "currency": "USD",
    "currency_symbol": "$",
    "gst_rate": 0.10
  }
}
```

---

## Development

### Project Structure

```
3d desktop/
│
├── desktop_app.py             # Main Python application (Eel)
├── config.py                   # Configuration management
├── utils.py                    # STL processing utilities
├── requirements.txt            # Python dependencies
│
├── machine_shop_desktop.spec  # PyInstaller specification
├── build.bat                   # Windows build script
│
├── web/                        # Frontend files
│   ├── index.html             # Main UI
│   └── js/
│       └── app.js             # JavaScript logic
│
└── README_DESKTOP.md          # This file
```

### Technologies Used

- **Python 3.11+** - Backend logic
- **Eel** - Python-JavaScript bridge for desktop GUI
- **PyInstaller** - Packaging to executable
- **PrusaSlicer** - STL file analysis
- **Tailwind CSS** - UI styling
- **Three.js** - 3D preview (optional, can be added)

### Building Custom Features

1. **Edit** `desktop_app.py` for backend logic
2. **Edit** `web/js/app.js` for frontend logic
3. **Edit** `web/index.html` for UI changes
4. **Run** `python desktop_app.py` to test
5. **Run** `build.bat` to create executable

### Exposing Python Functions to JavaScript

Use the `@eel.expose` decorator:

```python
@eel.expose
def my_function(param1, param2):
    # Your code here
    return {'success': True, 'result': 'value'}
```

Call from JavaScript:

```javascript
const result = await eel.my_function('value1', 'value2')();
console.log(result);
```

---

## Deployment

### Distributing Your Application

1. **Build** using `build.bat`
2. **Test** the executable thoroughly
3. **Package** the `dist\MachineShopSuite` folder
4. **Compress** to ZIP for distribution
5. **Include** PrusaSlicer setup instructions

### Creating an Installer (Optional)

Use tools like:
- **Inno Setup** - Free Windows installer creator
- **NSIS** - Nullsoft Scriptable Install System
- **InstallForge** - Simple installer builder

### Portable vs Installed

**Portable** (Current approach):
- ✅ No installation required
- ✅ Run from any folder
- ✅ Easy to move/copy
- ❌ No start menu shortcut
- ❌ No automatic updates

**Installed** (With installer):
- ✅ Start menu integration
- ✅ Automatic updates possible
- ✅ Professional appearance
- ❌ Requires installation
- ❌ More complex to create

---

## License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## Support

### Getting Help

- Check the troubleshooting section above
- Review `logs/desktop_app.log` for errors
- Verify `config.json` settings

### Reporting Issues

If you encounter issues:

1. Check logs in `logs/desktop_app.log`
2. Verify PrusaSlicer is properly installed
3. Test with a simple STL file first
4. Document the exact error message

---

## Credits

**Created by**: Burst Neuron (https://burstneuron.com)

**Powered by**:
- PrusaSlicer - https://www.prusa3d.com/prusaslicer/
- Eel Framework - https://github.com/python-eel/Eel
- PyInstaller - https://www.pyinstaller.org/

---

## Changelog

### Version 1.0.0 (Desktop Edition)

- ✨ Complete offline desktop application
- ✨ Bundled slicer support
- ✨ Simplified single-file quoting
- ✨ Real-time cost calculation
- ✨ Configurable materials and pricing
- ✨ Post-processing options
- ✨ GST/Tax calculation
- ✨ Multi-printer support
- ✨ Professional UI with Tailwind CSS

---

**Made with ❤️ for the maker community**

**Enjoy your offline 3D printing quote calculator!**
