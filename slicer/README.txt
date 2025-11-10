PRUSASLICER SETUP INSTRUCTIONS
================================

To enable STL file slicing in Machine Shop Suite, follow these steps:

1. Download PrusaSlicer:
   Visit: https://www.prusa3d.com/page/prusaslicer_424/
   Download the Windows version (portable ZIP recommended)

2. Extract PrusaSlicer:
   Extract the downloaded archive to any location

3. Copy the executable:
   Find 'prusa-slicer-console.exe' in the PrusaSlicer folder
   Copy it to THIS folder (slicer/)

4. Your directory structure should look like:
   slicer/
     - prusa-slicer-console.exe  ← Place here
     - README.txt (this file)

Alternative: Edit config.json and set the 'slicer' -> 'path' to point
to your existing PrusaSlicer installation.

For more help, see: DEBUGGING_GUIDE.md or run test_slicer.py
