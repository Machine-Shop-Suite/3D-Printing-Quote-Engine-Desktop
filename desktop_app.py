"""
Machine Shop Suite - 3D Printing Quote Engine - Desktop Application
Offline desktop version using Eel framework
"""
import eel
import os
import sys
import tempfile
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
import json
import shutil

from config import config
from utils import allowed_file, convert_stl_to_gcode, extract_filament_usage

# Setup paths
if getattr(sys, 'frozen', False):
    # Running as compiled executable
    BASE_DIR = Path(sys._MEIPASS)
    APP_DIR = Path(os.path.dirname(sys.executable))
else:
    # Running as script
    BASE_DIR = Path(__file__).parent
    APP_DIR = BASE_DIR

# Configure logging
if not os.path.exists('logs'):
    os.mkdir('logs')

file_handler = RotatingFileHandler('logs/desktop_app.log', maxBytes=10240000, backupCount=10)
file_handler.setFormatter(logging.Formatter(
    '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
))
file_handler.setLevel(logging.INFO)

logging.basicConfig(
    level=logging.INFO,
    handlers=[file_handler]
)
logger = logging.getLogger(__name__)
logger.info('Machine Shop Suite Desktop startup')

# Initialize Eel with the web folder
eel.init(str(BASE_DIR / 'web'))

# Temporary storage for uploaded files
temp_files = {}


# ============================================================================
# EXPOSED FUNCTIONS (Called from JavaScript)
# ============================================================================

@eel.expose
def get_initial_config():
    """Get initial configuration for the frontend"""
    try:
        return {
            'success': True,
            'config': {
                'materials': config.get_materials(),
                'print_qualities': config.get_print_qualities(),
                'infill_options': config.get('infill_options'),
                'pricing': config.get_pricing_config(),
                'printers': config.get_enabled_printers(),
                'post_processing': config.get_enabled_post_processing()
            }
        }
    except Exception as e:
        logger.error(f"Error getting config: {str(e)}")
        return {'success': False, 'error': 'Failed to load configuration'}


@eel.expose
def get_materials():
    """Get all available materials"""
    try:
        materials = config.get_materials()
        return {'success': True, 'materials': materials}
    except Exception as e:
        logger.error(f"Error getting materials: {str(e)}")
        return {'success': False, 'error': str(e)}


@eel.expose
def save_uploaded_file(file_data, filename):
    """
    Save uploaded file from JavaScript
    Returns a file ID that can be used for processing
    """
    try:
        import base64

        # Decode base64 data
        if ',' in file_data:
            file_data = file_data.split(',')[1]

        file_bytes = base64.b64decode(file_data)

        # Create temp file
        file_id = f"temp_{os.getpid()}_{filename}"
        file_path = os.path.join(tempfile.gettempdir(), file_id)

        with open(file_path, 'wb') as f:
            f.write(file_bytes)

        temp_files[file_id] = file_path
        logger.info(f"Saved uploaded file: {filename} as {file_id}")

        return {'success': True, 'file_id': file_id, 'filename': filename}

    except Exception as e:
        logger.error(f"Error saving file: {str(e)}")
        return {'success': False, 'error': f'Failed to save file: {str(e)}'}


@eel.expose
def analyze_stl_file(file_id, material, quality, infill_density, support, printer):
    """
    Analyze STL file and calculate print requirements
    Returns filament usage and estimated time
    """
    try:
        # Get file path
        if file_id not in temp_files:
            return {'success': False, 'error': 'File not found. Please upload again.'}

        input_path = temp_files[file_id]

        # Validate inputs
        material = material.lower()
        quality = quality.lower()
        printer = printer.lower()

        material_config = config.get_material(material)
        if not material_config:
            return {'success': False, 'error': f'Invalid material: {material}'}

        quality_config = config.get('print_quality', quality)
        if not quality_config:
            return {'success': False, 'error': f'Invalid quality: {quality}'}

        printer_config = config.get_printer(printer)
        if not printer_config:
            return {'success': False, 'error': f'Invalid printer: {printer}'}

        # Validate infill
        try:
            infill_density = max(5, min(100, int(infill_density)))
        except ValueError:
            return {'success': False, 'error': 'Invalid infill density'}

        # Prepare slicing parameters
        params = {
            'layer_height': quality_config.get('layer_height', 0.2),
            'infill_density': infill_density,
            'bed_temp': material_config.get('bed_temp', 60),
            'extruder_temp': material_config.get('extruder_temp', 210),
            'perimeter_speed': material_config.get('perimeter_speed', 60),
            'infill_speed': material_config.get('infill_speed', 80),
            'solid_infill_speed': material_config.get('solid_infill_speed', 60),
            'support': support
        }

        # Prepare output path
        output_filename = os.path.splitext(os.path.basename(input_path))[0] + ".gcode"
        output_path = os.path.join(tempfile.gettempdir(), f"temp_{os.getpid()}_{output_filename}")

        logger.info(f"Processing STL file: {file_id}")

        # Convert STL to G-code
        slicer_path = config.get_slicer_path()

        # If running as executable, use bundled slicer
        if getattr(sys, 'frozen', False):
            bundled_slicer = APP_DIR / 'slicer' / 'prusa-slicer-console.exe'
            if bundled_slicer.exists():
                slicer_path = str(bundled_slicer)
                logger.info(f"Using bundled slicer: {slicer_path}")

        success, error = convert_stl_to_gcode(input_path, output_path, params, slicer_path)

        if not success:
            logger.error(f"Slicing failed: {error}")
            return {'success': False, 'error': error}

        # Extract filament usage and time
        filament_info = extract_filament_usage(output_path)

        if 'error' in filament_info:
            logger.error(f"Failed to extract filament info: {filament_info['error']}")
            return {'success': False, 'error': filament_info['error']}

        # Clean up gcode file
        try:
            if os.path.exists(output_path):
                os.remove(output_path)
        except:
            pass

        return {
            'success': True,
            'data': filament_info
        }

    except Exception as e:
        logger.error(f"Error processing STL: {str(e)}")
        return {'success': False, 'error': f'Processing failed: {str(e)}'}


@eel.expose
def calculate_quote(data):
    """
    Calculate complete quote with pricing breakdown
    """
    try:
        # Extract parameters
        material = data.get('material', 'pla').lower()
        quality = data.get('quality', 'standard').lower()
        printer = data.get('printer', 'prusa_mk3s').lower()
        infill_density = int(data.get('infill_density', 20))
        quantity = int(data.get('quantity', 1))
        filament_weight_g = float(data.get('filament_weight_g', 0))
        print_time_hours = float(data.get('print_time_hours', 0))

        # Optional post-processing
        post_processing_keys = data.get('post_processing', [])
        if isinstance(post_processing_keys, str):
            post_processing_keys = [post_processing_keys] if post_processing_keys else []

        # Get configuration
        material_config = config.get_material(material)
        printer_config = config.get_printer(printer)
        pricing_config = config.get_pricing_config()
        pricing_mode = config.get_pricing_mode()

        if not material_config:
            return {'success': False, 'error': 'Invalid material'}
        if not printer_config:
            return {'success': False, 'error': 'Invalid printer'}

        # Currency
        currency = pricing_config.get('currency', 'INR')
        currency_symbol = pricing_config.get('currency_symbol', '₹')
        gst_rate = pricing_config.get('gst_rate', 0.18)

        # Check pricing mode
        if pricing_mode == 'per_gram':
            # Simple per-gram pricing
            per_gram_price = material_config.get('per_gram_price', 1.0)
            material_cost = filament_weight_g * per_gram_price

            # Post-processing costs (per unit)
            post_processing_cost_per_unit = 0
            post_processing_details = []

            for pp_key in post_processing_keys:
                pp_option = config.get_post_processing(pp_key)
                if pp_option and pp_option.get('enabled', True):
                    pp_price = pp_option.get('price', 0)
                    post_processing_cost_per_unit += pp_price
                    post_processing_details.append({
                        'key': pp_key,
                        'name': pp_option.get('name', pp_key),
                        'price': pp_price
                    })

            subtotal_per_unit = material_cost
            total_before_tax = (subtotal_per_unit * quantity) + (post_processing_cost_per_unit * quantity)
            gst_amount = total_before_tax * gst_rate
            total_price = total_before_tax + gst_amount

            return {
                'success': True,
                'quote': {
                    'breakdown': {
                        'pricing_mode': 'per_gram',
                        'per_gram_price': round(per_gram_price, 2),
                        'filament_weight_g': filament_weight_g,
                        'material_cost_per_unit': round(material_cost, 2),
                        'subtotal_per_unit': round(subtotal_per_unit, 2),
                        'quantity': quantity,
                        'subtotal_all_units': round(subtotal_per_unit * quantity, 2),
                        'post_processing_cost_per_unit': round(post_processing_cost_per_unit, 2),
                        'post_processing_cost_total': round(post_processing_cost_per_unit * quantity, 2),
                        'post_processing_details': post_processing_details,
                        'total_before_tax': round(total_before_tax, 2),
                        'gst_rate_percent': round(gst_rate * 100, 2),
                        'gst_amount': round(gst_amount, 2),
                        'total_price': round(total_price, 2)
                    },
                    'currency': currency,
                    'currency_symbol': currency_symbol,
                    'print_details': {
                        'material': material,
                        'material_name': material_config.get('name', material.upper()),
                        'printer': printer,
                        'printer_name': printer_config.get('name', printer.upper()),
                        'quality': quality,
                        'infill_density': infill_density,
                        'filament_weight_g': filament_weight_g,
                        'print_time_hours': print_time_hours,
                        'quantity': quantity
                    }
                }
            }

        # Custom pricing mode
        material_price_per_kg = material_config.get('price_per_kg', 1000)
        material_cost = (filament_weight_g / 1000) * material_price_per_kg

        electricity_rate = pricing_config.get('electricity_rate_per_kwh', 7)
        printer_power_kw = pricing_config.get('printer_power_watts', 1000) / 1000
        electricity_cost = printer_power_kw * print_time_hours * electricity_rate

        depreciation_cost = pricing_config.get('depreciation_per_hour', 50) * print_time_hours
        other_costs = pricing_config.get('other_costs_per_print', 20)
        base_cost = pricing_config.get('base_cost', 150)

        cost_before_markup = material_cost + electricity_cost + depreciation_cost + other_costs + base_cost
        markup_multiplier = printer_config.get('markup_multiplier', 1.3)
        subtotal_per_unit = cost_before_markup * markup_multiplier

        # Post-processing costs
        post_processing_cost_per_unit = 0
        post_processing_details = []

        for pp_key in post_processing_keys:
            pp_option = config.get_post_processing(pp_key)
            if pp_option and pp_option.get('enabled', True):
                pp_price = pp_option.get('price', 0)
                post_processing_cost_per_unit += pp_price
                post_processing_details.append({
                    'key': pp_key,
                    'name': pp_option.get('name', pp_key),
                    'price': pp_price
                })

        total_before_tax = (subtotal_per_unit * quantity) + (post_processing_cost_per_unit * quantity)
        gst_amount = total_before_tax * gst_rate
        total_price = total_before_tax + gst_amount

        return {
            'success': True,
            'quote': {
                'breakdown': {
                    'pricing_mode': 'custom',
                    'material_cost_per_unit': round(material_cost, 2),
                    'electricity_cost_per_unit': round(electricity_cost, 2),
                    'depreciation_cost_per_unit': round(depreciation_cost, 2),
                    'other_costs_per_unit': round(other_costs, 2),
                    'base_cost_per_unit': round(base_cost, 2),
                    'cost_before_markup': round(cost_before_markup, 2),
                    'markup_multiplier': markup_multiplier,
                    'subtotal_per_unit': round(subtotal_per_unit, 2),
                    'quantity': quantity,
                    'subtotal_all_units': round(subtotal_per_unit * quantity, 2),
                    'post_processing_cost_per_unit': round(post_processing_cost_per_unit, 2),
                    'post_processing_cost_total': round(post_processing_cost_per_unit * quantity, 2),
                    'post_processing_details': post_processing_details,
                    'total_before_tax': round(total_before_tax, 2),
                    'gst_rate_percent': round(gst_rate * 100, 2),
                    'gst_amount': round(gst_amount, 2),
                    'total_price': round(total_price, 2)
                },
                'currency': currency,
                'currency_symbol': currency_symbol,
                'print_details': {
                    'material': material,
                    'material_name': material_config.get('name', material.upper()),
                    'printer': printer,
                    'printer_name': printer_config.get('name', printer.upper()),
                    'quality': quality,
                    'infill_density': infill_density,
                    'filament_weight_g': filament_weight_g,
                    'print_time_hours': print_time_hours,
                    'quantity': quantity
                }
            }
        }

    except Exception as e:
        logger.error(f"Error calculating quote: {str(e)}")
        return {'success': False, 'error': f'Calculation failed: {str(e)}'}


@eel.expose
def get_settings():
    """Get current application settings"""
    try:
        return {
            'success': True,
            'settings': config.config_data
        }
    except Exception as e:
        logger.error(f"Error getting settings: {str(e)}")
        return {'success': False, 'error': str(e)}


@eel.expose
def save_settings(new_settings):
    """Update application settings"""
    try:
        # Update configuration
        config.config_data = new_settings

        # Save to file
        if config.save():
            logger.info("Settings updated successfully")
            return {'success': True, 'message': 'Settings updated successfully'}
        else:
            return {'success': False, 'error': 'Failed to save settings'}

    except Exception as e:
        logger.error(f"Error updating settings: {str(e)}")
        return {'success': False, 'error': str(e)}


@eel.expose
def cleanup_temp_files():
    """Clean up temporary files"""
    try:
        for file_id, file_path in list(temp_files.items()):
            try:
                if os.path.exists(file_path):
                    os.remove(file_path)
                del temp_files[file_id]
            except Exception as e:
                logger.warning(f"Failed to delete temp file {file_path}: {str(e)}")
        return {'success': True}
    except Exception as e:
        logger.error(f"Error cleaning up temp files: {str(e)}")
        return {'success': False, 'error': str(e)}


# ============================================================================
# MAIN APPLICATION
# ============================================================================

def main():
    """Start the desktop application"""
    try:
        logger.info("Starting Machine Shop Suite Desktop")

        # Start Eel with Chrome app mode
        eel.start('index.html',
                  mode='chrome',
                  size=(1280, 800),
                  port=8080,
                  block=True,
                  cmdline_args=['--disable-http-cache', '--disable-gpu'])

    except (SystemExit, KeyboardInterrupt):
        logger.info("Application closed by user")
    except Exception as e:
        logger.error(f"Application error: {str(e)}")
        raise


if __name__ == '__main__':
    main()
