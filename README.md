# Machine Shop Suite - Desktop Edition 🖥️

<div align="center">

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows-blue.svg)
![Python](https://img.shields.io/badge/python-3.11+-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-orange.svg)

**Complete Offline 3D Printing Quote Calculator**

A professional, standalone desktop application for calculating accurate 3D printing quotes. Upload STL files, configure print settings, and get instant cost breakdowns—all without an internet connection!

**[Download](https://github.com/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop/releases) • [Documentation](README_DESKTOP.md) • [Report Bug](https://github.com/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop/issues)**

![Screenshot Placeholder](https://via.placeholder.com/800x400/ff5733/ffffff?text=Machine+Shop+Suite+Screenshot)

</div>

---

## ✨ Features

### 🎯 Core Capabilities
- **100% Offline Operation** - No internet required after installation
- **Standalone Executable** - Single .exe file with all dependencies bundled
- **STL File Analysis** - Upload and process 3D model files
- **Accurate Quote Calculation** - Real-time pricing with detailed cost breakdown
- **Integrated Slicer** - PrusaSlicer integration for precise filament estimation

### 💼 Business Features
- **Multiple Materials** - PLA, ABS, PETG, TPU, Nylon (fully customizable)
- **Print Quality Presets** - Draft, Standard, Fine, Ultra Fine
- **Printer Management** - Support for multiple printer profiles
- **Post-Processing Options** - Sanding, painting, polishing, threading
- **Tax Calculation** - Built-in GST/VAT support
- **Multi-Currency** - Configure your preferred currency and symbol

### ⚙️ Technical Features
- **Portable** - Run from any folder or USB drive
- **Easy Distribution** - Just ZIP and share
- **JSON Configuration** - Edit all settings via config file
- **Detailed Logging** - Track errors and application behavior
- **Modern UI** - Clean, responsive interface built with Tailwind CSS

---

## 🚀 Quick Start

### For End Users

1. **Download** the [latest release](https://github.com/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop/releases)
2. **Extract** the ZIP file to any folder
3. **Setup PrusaSlicer** (one-time):
   - Download from https://www.prusa3d.com/page/prusaslicer_424/
   - Copy `prusa-slicer-console.exe` to the `slicer` folder
4. **Run** `MachineShopSuite.exe`

That's it! 🎉

### For Developers

```bash
# Clone repository
git clone https://github.com/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop.git
cd 3D-Printing-Quote-Engine-Desktop

# Build executable
build.bat

# Or run in development mode
run_dev.bat
```

---

## 📖 How It Works

1. **Upload** your STL file (drag & drop or click)
2. **Configure** settings:
   - Select printer
   - Choose material
   - Set print quality
   - Adjust infill (5-100%)
   - Set quantity
3. **Calculate** - Get instant quote with breakdown
4. **Review** detailed cost analysis:
   - Material cost
   - Electricity
   - Machine depreciation
   - Operational costs
   - Tax calculation
   - **Total price**

---

## 💻 System Requirements

- **OS**: Windows 10 or later (64-bit)
- **RAM**: 2 GB minimum, 4 GB recommended
- **Disk**: 200 MB for application + space for STL files
- **Screen**: 1280x800 minimum resolution
- **PrusaSlicer**: Required for STL processing (free download)

---

## 📦 Installation

### Option 1: Pre-Built Package (Recommended)

1. Download the latest [release](https://github.com/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop/releases)
2. Extract to: `C:\MachineShopSuite\` (or any location)
3. Download [PrusaSlicer](https://www.prusa3d.com/page/prusaslicer_424/)
4. Copy `prusa-slicer-console.exe` to `MachineShopSuite\slicer\`
5. Run `MachineShopSuite.exe`

### Option 2: Build From Source

**Requirements:**
- Python 3.11+
- Git (optional)

**Steps:**

```bash
# Clone repository
git clone https://github.com/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop.git
cd 3D-Printing-Quote-Engine-Desktop

# Run build script
build.bat

# Application will be in: dist\MachineShopSuite\
```

### Verification

Run the test script to verify PrusaSlicer setup:

```bash
python test_slicer.py
```

Should output: `✓ ALL TESTS PASSED!`

---

## ⚙️ Configuration

All settings are in `config.json`. Edit with any text editor.

### Quick Configuration Examples

**Change Currency:**
```json
{
  "pricing": {
    "currency": "USD",
    "currency_symbol": "$",
    "gst_rate": 0.10
  }
}
```

**Add New Material:**
```json
{
  "materials": {
    "carbon_fiber": {
      "name": "Carbon Fiber PLA",
      "price_per_kg": 2500,
      "density_g_cm3": 1.30,
      "bed_temp": 60,
      "extruder_temp": 220
    }
  }
}
```

**Update Prices:**
```json
{
  "materials": {
    "pla": {
      "price_per_kg": 900
    }
  }
}
```

See [Full Configuration Guide](README_DESKTOP.md#configuration)

---

## 🛠️ Troubleshooting

### Common Issues

**"PrusaSlicer not found"**
- Download from https://www.prusa3d.com/page/prusaslicer_424/
- Copy `prusa-slicer-console.exe` to `slicer/` folder

**"Unknown slicing error"**
```bash
# Run diagnostic test
python test_slicer.py
```

**App won't start**
- Right-click exe → Properties → Unblock
- Run as Administrator
- Check `logs/desktop_app.log`

**For more help:** See [Debugging Guide](DEBUGGING_GUIDE.md)

---

## 📁 Project Structure

```
machine-shop-suite/
│
├── desktop_app.py              # Main application
├── config.py                   # Configuration management
├── utils.py                    # STL processing utilities
├── requirements.txt            # Python dependencies
│
├── build.bat                   # Build script (Windows)
├── run_dev.bat                # Development mode script
├── test_slicer.py             # PrusaSlicer diagnostic tool
│
├── machine_shop_desktop.spec  # PyInstaller build config
│
├── web/                        # UI files (HTML/CSS/JS)
│   ├── index.html
│   └── js/
│       └── app.js
│
├── slicer/                     # PrusaSlicer location
│   └── README.txt             # Setup instructions
│
├── .github/                    # GitHub templates
│   └── ISSUE_TEMPLATE/
│
├── config.json                 # User configuration
│
├── .gitignore                  # Git ignore rules
├── LICENSE                     # MIT License
├── README.md                   # This file
├── README_DESKTOP.md          # Detailed user manual
├── DEBUGGING_GUIDE.md         # Troubleshooting guide
└── CONTRIBUTING.md            # Contribution guidelines
```

---

## 🎓 Documentation

- **[README_DESKTOP.md](README_DESKTOP.md)** - Complete user manual with detailed configuration
- **[DEBUGGING_GUIDE.md](DEBUGGING_GUIDE.md)** - Comprehensive troubleshooting guide
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - How to contribute to the project

---

## 🤝 Contributing

Contributions welcome! Please feel free to submit a Pull Request.

### Development Setup

```bash
# Fork and clone
git clone https://github.com/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop.git
cd 3D-Printing-Quote-Engine-Desktop

# Install dependencies
pip install -r requirements.txt

# Run in dev mode
run_dev.bat

# Make changes and test
python test_slicer.py

# Build
build.bat
```

### Code Guidelines

- Follow PEP 8 for Python
- Add comments for complex logic
- Test thoroughly before submitting
- Update documentation as needed

---

## 🗺️ Roadmap

- [ ] 3D STL preview viewer
- [ ] Batch processing multiple files
- [ ] PDF quote export
- [ ] Quote history database
- [ ] Multi-language support
- [ ] Auto-update system
- [ ] macOS and Linux versions
- [ ] Cloud sync for quotes

Vote on features: [GitHub Issues](https://github.com/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop/issues)

---

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

**TL;DR:**
- ✅ Commercial use allowed
- ✅ Modification allowed
- ✅ Distribution allowed
- ✅ Private use allowed

---

## 🙏 Acknowledgments

### Created By
**[Burst Neuron](https://burstneuron.com)**
- Website: https://burstneuron.com
- Email: burstneuron1729@gmail.com

### Powered By
- **[PrusaSlicer](https://www.prusa3d.com/prusaslicer/)** - STL slicing engine
- **[Eel](https://github.com/python-eel/Eel)** - Desktop GUI framework
- **[PyInstaller](https://www.pyinstaller.org/)** - Executable packaging
- **[Tailwind CSS](https://tailwindcss.com/)** - UI styling

### Special Thanks
- Prusa Research for open-sourcing PrusaSlicer
- The 3D printing community for feedback and testing

---

## 📞 Support

### Community Support

- **Documentation**: Read [README_DESKTOP.md](README_DESKTOP.md)
- **Issues**: [GitHub Issues](https://github.com/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop/discussions)

### Professional Services

**[Burst Neuron](https://burstneuron.com)** offers:
- 🚀 Production deployment
- ⚙️ Custom features
- 🔧 System integration
- 🎓 Training
- 🛠️ Support contracts

Contact: [burstneuron1729@gmail.com](mailto:burstneuron1729@gmail.com?subject=Machine%20Shop%20Suite%20Support)

---

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop&type=Date)](https://star-history.com/#Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop&Date)

---

## 📊 Stats

![GitHub stars](https://img.shields.io/github/stars/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop?style=social)
![GitHub forks](https://img.shields.io/github/forks/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop?style=social)

---

<div align="center">

**Made with ❤️ for the 3D printing community**

[⬆ Back to Top](#machine-shop-suite---desktop-edition-)

</div>
