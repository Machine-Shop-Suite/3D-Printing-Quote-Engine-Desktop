# Debugging Guide - Slicing Errors

## Quick Debug Steps

### Step 1: Run the Test Script

```batch
python test_slicer.py
```

This script will:
- ✅ Check if PrusaSlicer exists
- ✅ Test if it can run
- ✅ Create a test STL file
- ✅ Perform actual slicing
- ✅ Show detailed error messages

### Step 2: Check Logs

Open `logs/desktop_app.log` to see detailed error messages.

---

## Common Error Messages & Solutions

### Error: "PrusaSlicer not found"

**Cause**: PrusaSlicer executable is missing

**Solution**:
1. Download PrusaSlicer: https://www.prusa3d.com/page/prusaslicer_424/
2. Extract the ZIP file
3. Find `prusa-slicer-console.exe`
4. Copy it to: `slicer/prusa-slicer-console.exe`

**Verify**:
```batch
dir slicer\prusa-slicer-console.exe
```

Should show the file (~30-40 MB)

---

### Error: "Unknown slicing error"

**Cause**: PrusaSlicer failed but didn't provide details

**Debug Steps**:

1. **Run test script**:
   ```batch
   python test_slicer.py
   ```

2. **Check PrusaSlicer manually**:
   ```batch
   slicer\prusa-slicer-console.exe --version
   ```

3. **Test with simple STL**:
   - Use the test cube created by `test_slicer.py`
   - Located in: `test_files/test_cube.stl`

4. **Check logs**:
   ```batch
   type logs\desktop_app.log
   ```

---

### Error: "Slicing failed: Error loading model"

**Cause**: Invalid or corrupted STL file

**Solutions**:

1. **Verify STL file**:
   - Open in a 3D viewer (Windows 3D Viewer, Blender, etc.)
   - Check if it displays correctly

2. **Re-export STL**:
   - Open in your CAD software
   - Export as STL again
   - Use ASCII format if binary fails

3. **Repair STL**:
   - Use Microsoft 3D Builder (free, built into Windows)
   - Open STL → Save → Fixes automatically
   - Or use online tools like Netfabb

4. **Check file size**:
   - Max: 100 MB (configurable in config.json)
   - Large files may need simplification

---

### Error: "FileNotFoundError" or "Missing DLL"

**Cause**: Missing dependencies for PrusaSlicer

**Solutions**:

1. **Install Visual C++ Redistributable**:
   - Download from: https://aka.ms/vs/17/release/vc_redist.x64.exe
   - Install and restart computer

2. **Use portable PrusaSlicer**:
   - Download the portable ZIP version
   - Contains all required DLLs
   - Extract fully before copying exe

3. **Check Windows updates**:
   - Ensure Windows is up to date
   - Some DLLs come from Windows updates

---

### Error: "Slicing timeout"

**Cause**: STL file too complex or system overloaded

**Solutions**:

1. **Simplify model**:
   - Reduce triangle count
   - Use mesh decimation tools

2. **Increase timeout**:
   - Edit `config.json`:
   ```json
   {
     "slicer": {
       "timeout_seconds": 600
     }
   }
   ```

3. **Close other applications**:
   - Free up RAM and CPU
   - Close browsers, heavy apps

---

### Error: "G-code file was not created"

**Cause**: Permission issues or disk space

**Solutions**:

1. **Check disk space**:
   ```batch
   wmic logicaldisk get size,freespace,caption
   ```

2. **Check permissions**:
   - Run as Administrator
   - Check temp folder access: `%TEMP%`

3. **Try different location**:
   - Edit `config.json` to use different temp folder

---

### Error: "Path contains invalid characters"

**Cause**: File path has special characters or is too long

**Solutions**:

1. **Move application**:
   - Use simple path: `C:\MachineShop\`
   - Avoid spaces, special characters, non-English characters

2. **Rename STL file**:
   - Use simple names: `model.stl`
   - Avoid: `my model (v2) [final].stl`

3. **Shorten path**:
   - Windows has 260 character path limit
   - Move closer to C:\ drive root

---

## Advanced Debugging

### Enable Verbose Logging

Edit `desktop_app.py`, change:

```python
logging.basicConfig(
    level=logging.DEBUG,  # Changed from INFO
    handlers=[file_handler]
)
```

### Test PrusaSlicer Manually

```batch
# Test version
slicer\prusa-slicer-console.exe --version

# Test slicing
slicer\prusa-slicer-console.exe --export-gcode your_file.stl --output test.gcode
```

### Check Command Output

The application now prints the exact PrusaSlicer command to the console. Copy and run it manually:

```batch
python desktop_app.py
# Upload file and process
# Copy the command from output
# Run it manually in cmd
```

### Test with Different Files

1. **Simple cube** (test_slicer.py creates this)
2. **Downloaded model** from Thingiverse
3. **Your actual file**

If simple files work but yours don't, the issue is with your STL file.

---

## Diagnostic Checklist

Run through this checklist:

```
[ ] Python 3.11+ installed
[ ] Dependencies installed (pip install -r requirements.txt)
[ ] PrusaSlicer exists at: slicer/prusa-slicer-console.exe
[ ] PrusaSlicer version command works
[ ] Visual C++ Redistributable installed
[ ] Disk has free space (>500 MB)
[ ] Application has write permissions
[ ] STL file is valid
[ ] STL file size < 100 MB
[ ] Path has no special characters
[ ] test_slicer.py passes all tests
```

---

## Getting Detailed Error Information

### Method 1: Run in Development Mode

```batch
run_dev.bat
```

This shows console output with detailed errors.

### Method 2: Check Logs

```batch
type logs\desktop_app.log
```

Look for:
- "Running PrusaSlicer command:" - The exact command used
- "PrusaSlicer stdout:" - Standard output
- "PrusaSlicer stderr:" - Error messages

### Method 3: Run Test Script

```batch
python test_slicer.py > debug_output.txt 2>&1
```

Saves all output to `debug_output.txt`

---

## System-Specific Issues

### Windows 11

- **Issue**: SmartScreen blocks PrusaSlicer
- **Solution**: Right-click exe → Properties → Unblock

### Windows 10

- **Issue**: Defender quarantines exe
- **Solution**: Add exception in Windows Security

### Antivirus Software

- **Issue**: Blocks executable or DLLs
- **Solution**: Add application folder to whitelist

### Network Drives

- **Issue**: Cannot execute from network location
- **Solution**: Copy to local drive (C:\)

---

## Still Having Issues?

If none of the above helps, collect this information:

### 1. System Info

```batch
systeminfo > system_info.txt
```

### 2. Test Script Output

```batch
python test_slicer.py > test_output.txt 2>&1
```

### 3. Application Logs

```batch
copy logs\desktop_app.log debug_app.log
```

### 4. PrusaSlicer Info

```batch
slicer\prusa-slicer-console.exe --version > slicer_info.txt 2>&1
```

### 5. Config File

```batch
copy config.json debug_config.json
```

### 6. Describe the Issue

- What are you trying to do?
- What error message do you see?
- When does it happen?
- Does test_slicer.py work?

---

## Common Solutions Summary

| Symptom | Most Likely Cause | Quick Fix |
|---------|------------------|-----------|
| "PrusaSlicer not found" | Missing exe | Download and copy to slicer/ |
| "DLL missing" | No VC++ Redist | Install VC++ Redistributable |
| "Invalid STL" | Corrupted file | Repair with 3D Builder |
| Timeout | File too complex | Simplify model or increase timeout |
| Permission error | No write access | Run as Administrator |
| Path error | Special chars | Use simple path |

---

## Prevention Tips

1. **Keep PrusaSlicer updated** - Download latest version
2. **Test STL files** - Open in viewer before processing
3. **Use simple paths** - No spaces, short path
4. **Check logs regularly** - Catch issues early
5. **Run test_slicer.py** - After changes or updates

---

## Need More Help?

1. **Check logs**: `logs/desktop_app.log`
2. **Run test**: `python test_slicer.py`
3. **Read error message**: Now much more detailed
4. **Try simple file**: Use test_cube.stl
5. **Update Windows**: Install all updates
6. **Reinstall PrusaSlicer**: Fresh download

---

**Most issues are fixed by:**
1. Installing Visual C++ Redistributable
2. Using portable PrusaSlicer version
3. Running as Administrator
4. Using simple file paths

Good luck debugging! 🔧
