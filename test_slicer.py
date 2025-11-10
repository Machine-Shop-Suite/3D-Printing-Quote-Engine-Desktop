"""
PrusaSlicer Debug Script
Run this to test if PrusaSlicer is working correctly
"""
import os
import sys
import subprocess
from config import config

print("=" * 70)
print("PRUSASLICER DEBUG TEST")
print("=" * 70)
print()

# Step 1: Check configuration
print("[1] Checking Configuration...")
slicer_path = config.get_slicer_path()
print(f"    Slicer path from config: {slicer_path}")
print()

# Step 2: Check if file exists
print("[2] Checking if PrusaSlicer exists...")
if os.path.exists(slicer_path):
    print(f"    ✓ Found at: {slicer_path}")
    file_size = os.path.getsize(slicer_path) / (1024 * 1024)
    print(f"    ✓ File size: {file_size:.2f} MB")
else:
    print(f"    ✗ NOT FOUND at: {slicer_path}")
    print()
    print("TROUBLESHOOTING:")
    print("1. Download PrusaSlicer from:")
    print("   https://www.prusa3d.com/page/prusaslicer_424/")
    print()
    print("2. Extract the ZIP file")
    print()
    print("3. Find 'prusa-slicer-console.exe' and copy it to:")
    print(f"   {os.path.dirname(slicer_path)}")
    print()
    sys.exit(1)
print()

# Step 3: Test PrusaSlicer command
print("[3] Testing PrusaSlicer command...")
try:
    # Try --help instead of --version (more reliable)
    result = subprocess.run(
        [slicer_path, "--help"],
        capture_output=True,
        text=True,
        timeout=10
    )

    # PrusaSlicer returns 0 for --help
    if result.returncode == 0 or "PrusaSlicer" in result.stdout or "usage" in result.stdout.lower():
        print(f"    ✓ PrusaSlicer executable is valid")
        # Try to extract version from help output if available
        if "PrusaSlicer" in result.stdout:
            first_line = result.stdout.split('\n')[0]
            print(f"      {first_line[:80]}")
    else:
        print(f"    ⚠ Command returned code: {result.returncode}")
        print(f"    But executable seems valid, continuing...")
except FileNotFoundError:
    print(f"    ✗ Cannot execute: {slicer_path}")
    print("    Check if the file is a valid executable")
    sys.exit(1)
except subprocess.TimeoutExpired:
    print("    ✗ Command timed out")
    sys.exit(1)
except Exception as e:
    print(f"    ✗ Error: {str(e)}")
    sys.exit(1)
print()

# Step 4: Find test STL file
print("[4] Looking for test STL file...")
test_stl_dir = os.path.join(os.path.dirname(__file__), "test_files")

# Look for any STL files in test_files directory
test_stl_path = None
if os.path.exists(test_stl_dir):
    stl_files = [f for f in os.listdir(test_stl_dir) if f.lower().endswith('.stl')]
    if stl_files:
        test_stl_path = os.path.join(test_stl_dir, stl_files[0])
        print(f"    ✓ Found STL file: {stl_files[0]}")
        file_size = os.path.getsize(test_stl_path) / (1024 * 1024)
        print(f"    ✓ File size: {file_size:.2f} MB")
    else:
        print(f"    ✗ No STL files found in {test_stl_dir}")
        print()
        print("INSTRUCTIONS:")
        print(f"1. Place an STL file in: {test_stl_dir}")
        print("2. Run this script again")
        sys.exit(1)
else:
    print(f"    ✗ Directory not found: {test_stl_dir}")
    print()
    print("INSTRUCTIONS:")
    print(f"1. Create directory: {test_stl_dir}")
    print("2. Place an STL file in it")
    print("3. Run this script again")
    sys.exit(1)
print()

# Step 5: Test slicing
print("[5] Testing actual slicing...")
print("    This may take 10-30 seconds...")
output_path = os.path.join(test_stl_dir, "test_output.gcode")

# Remove old output if exists
if os.path.exists(output_path):
    os.remove(output_path)

# Build command
cmd = [
    slicer_path,
    '--export-gcode',
    test_stl_path,
    '--output', output_path,
    '--layer-height', '0.2',
    '--fill-density', '20%',
]

print(f"    Command: {' '.join(cmd)}")
print()

try:
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=60
    )

    print(f"    Return code: {result.returncode}")

    if result.stdout:
        print(f"    Standard output:")
        stdout_lines = result.stdout.split('\n')
        for line in stdout_lines[:10]:  # First 10 lines
            print(f"      {line}")
        if len(stdout_lines) > 10:
            total_lines = len(stdout_lines)
            print(f"      ... ({total_lines} lines total)")

    if result.stderr:
        print(f"    Standard error:")
        stderr_lines = result.stderr.split('\n')
        for line in stderr_lines[:10]:  # First 10 lines
            print(f"      {line}")
        if len(stderr_lines) > 10:
            total_lines = len(stderr_lines)
            print(f"      ... ({total_lines} lines total)")

    print()

    if result.returncode != 0:
        print("    ✗ SLICING FAILED!")
        print()
        print("COMMON ISSUES:")
        print("1. Missing DLL files - Install Visual C++ Redistributable")
        print("2. Corrupted PrusaSlicer - Re-download and extract")
        print("3. Invalid STL file - Try a different model")
        print("4. Path issues - Avoid spaces and special characters")
        sys.exit(1)

    # Check if output file was created
    if os.path.exists(output_path):
        output_size = os.path.getsize(output_path) / 1024
        print(f"    ✓ G-code created successfully!")
        print(f"    ✓ Output file: {output_path}")
        print(f"    ✓ Size: {output_size:.2f} KB")

        # Try to read filament info
        with open(output_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

            # Look for filament usage
            import re
            g_match = re.search(r';\s*filament\s+used\s*\[g\]\s*=\s*([\d.]+)', content, re.IGNORECASE)
            time_match = re.search(r';\s*estimated\s+printing\s+time.*?=\s*(.+?)(?:\n|$)', content, re.IGNORECASE)

            if g_match:
                print(f"    ✓ Filament weight: {g_match.group(1)}g")
            if time_match:
                print(f"    ✓ Print time: {time_match.group(1).strip()}")
    else:
        print("    ✗ G-code file was not created")
        print(f"    Expected at: {output_path}")
        sys.exit(1)

except subprocess.TimeoutExpired:
    print("    ✗ Slicing timed out (>60 seconds)")
    print("    The file may be too complex or PrusaSlicer is hanging")
    sys.exit(1)
except Exception as e:
    print(f"    ✗ Unexpected error: {str(e)}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print()
print("=" * 70)
print("✓ ALL TESTS PASSED!")
print("=" * 70)
print()
print("PrusaSlicer is working correctly. If you're still getting errors")
print("in the application, check:")
print()
print("1. logs/desktop_app.log for detailed error messages")
print("2. Ensure your STL files are valid")
print("3. Try with a simple STL file first")
print()
print("Test files location:", test_stl_dir)
print()
