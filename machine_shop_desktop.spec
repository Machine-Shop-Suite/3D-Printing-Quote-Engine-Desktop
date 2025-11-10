# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Machine Shop Suite Desktop
This creates a standalone Windows executable with all dependencies bundled
"""

block_cipher = None

import sys
import os
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

# Get the project directory
project_dir = os.path.abspath(SPECPATH)

# Collect Eel files
eel_datas = collect_data_files('eel')

# Define data files to include
datas = [
    ('web', 'web'),  # Web assets (HTML, CSS, JS)
    ('config.json', '.'),  # Default configuration file
]

# Add Eel data files
datas.extend(eel_datas)

# Collect all hidden imports
hiddenimports = []
hiddenimports.extend(collect_submodules('eel'))

a = Analysis(
    ['desktop_app.py'],
    pathex=[project_dir],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'matplotlib',
        'numpy',
        'PIL',
        'scipy',
        'pandas',
        'tkinter',
        '_tkinter',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='MachineShopSuite',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,  # Set to False to hide console window
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # Add icon='icon.ico' if you have an icon file
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='MachineShopSuite',
)
