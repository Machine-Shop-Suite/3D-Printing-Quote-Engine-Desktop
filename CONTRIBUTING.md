# Contributing to Machine Shop Suite

First off, thank you for considering contributing to Machine Shop Suite! It's people like you that make this tool better for everyone.

## Ways to Contribute

- 🐛 **Report bugs** - Found a bug? Let us know!
- 💡 **Suggest features** - Have an idea? We'd love to hear it!
- 📝 **Improve documentation** - Help others understand the project
- 💻 **Write code** - Submit pull requests
- 🧪 **Test** - Help test new features and report issues

## Getting Started

### Development Setup

1. **Fork** the repository on GitHub
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/YOUR-USERNAME/3D-Printing-Quote-Engine-Desktop.git
   cd 3D-Printing-Quote-Engine-Desktop
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Test the application**:
   ```bash
   # Run in dev mode
   run_dev.bat

   # Test PrusaSlicer integration
   python test_slicer.py
   ```

### Making Changes

1. **Create a branch** for your feature or fix:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**:
   - Backend: Edit `desktop_app.py`, `config.py`, or `utils.py`
   - Frontend: Edit files in `web/` folder
   - Documentation: Update relevant `.md` files

3. **Test your changes**:
   ```bash
   # Test in development
   run_dev.bat

   # Build and test executable
   build.bat
   ```

4. **Commit your changes**:
   ```bash
   git add .
   git commit -m "Add: Brief description of your changes"
   ```

5. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create a Pull Request** on GitHub

## Code Guidelines

### Python Code

- Follow **PEP 8** style guide
- Use meaningful variable and function names
- Add **docstrings** to functions
- Include **type hints** where helpful
- Keep functions focused (single responsibility)

Example:
```python
def calculate_material_cost(weight_g: float, price_per_kg: float) -> float:
    """
    Calculate material cost based on weight and price.

    Args:
        weight_g: Filament weight in grams
        price_per_kg: Price per kilogram in currency units

    Returns:
        Material cost in currency units
    """
    return (weight_g / 1000) * price_per_kg
```

### JavaScript Code

- Use modern ES6+ syntax
- Use `const` and `let`, not `var`
- Add comments for complex logic
- Follow existing code style

### Commit Messages

Use clear, descriptive commit messages:

- **Add:** New feature
- **Fix:** Bug fix
- **Update:** Changes to existing feature
- **Refactor:** Code restructuring
- **Docs:** Documentation changes
- **Test:** Adding or updating tests

Examples:
```
Add: Support for multi-currency display
Fix: STL upload issue with large files
Update: Improve error messages for PrusaSlicer
Docs: Add configuration examples to README
```

## Reporting Bugs

### Before Submitting

1. **Check existing issues** - Maybe it's already reported
2. **Test with latest version** - Ensure bug still exists
3. **Run diagnostics**:
   ```bash
   python test_slicer.py
   ```

### Bug Report Template

When reporting a bug, include:

```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '...'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**System Info:**
 - OS: [e.g., Windows 10]
 - Python Version: [e.g., 3.11.5]
 - Application Version: [e.g., 1.0.0]

**Logs**
Attach `logs/desktop_app.log` if relevant.

**Additional context**
Any other context about the problem.
```

## Suggesting Features

### Feature Request Template

```markdown
**Is your feature request related to a problem?**
A clear description of the problem.

**Describe the solution you'd like**
What you want to happen.

**Describe alternatives you've considered**
Other solutions or features you've considered.

**Additional context**
Screenshots, mockups, or examples.
```

## Pull Request Process

1. **Update documentation** - If needed, update README, guides, etc.
2. **Test thoroughly** - Ensure your code works in both dev and built versions
3. **Update CHANGELOG** - If there is one
4. **Follow code style** - Match existing code formatting
5. **Keep PRs focused** - One feature/fix per PR

### PR Checklist

Before submitting, ensure:

- [ ] Code follows style guidelines
- [ ] All tests pass (`python test_slicer.py`)
- [ ] Application builds successfully (`build.bat`)
- [ ] Documentation updated if needed
- [ ] Commit messages are clear
- [ ] PR description explains changes

### PR Template

```markdown
**What does this PR do?**
Brief description of changes.

**Related Issue**
Fixes #[issue number]

**Changes Made**
- Changed X to Y
- Added feature Z
- Fixed bug in A

**Testing Done**
- [ ] Tested in development mode
- [ ] Built and tested executable
- [ ] Tested with sample STL files
- [ ] Verified on clean Windows install

**Screenshots**
If applicable, add screenshots of changes.
```

## Development Tips

### Testing Locally

```bash
# Quick test
run_dev.bat

# Full test with PrusaSlicer
python test_slicer.py

# Build and test
build.bat
# Then run: dist\MachineShopSuite\MachineShopSuite.exe
```

### Debugging

- Check `logs/desktop_app.log` for errors
- Use `print()` statements (they appear in console when using `run_dev.bat`)
- Test with simple STL files first
- Use `test_slicer.py` to isolate PrusaSlicer issues

### Common Development Tasks

**Add a new material:**
1. Edit default config in `config.py`
2. Test with `run_dev.bat`
3. Update documentation

**Modify UI:**
1. Edit `web/index.html` or `web/js/app.js`
2. Refresh browser in dev mode
3. Test interactions

**Change calculation logic:**
1. Edit `desktop_app.py` (for quote calculation)
2. Edit `utils.py` (for STL processing)
3. Test with various inputs

## Code Review Process

1. Maintainers will review your PR
2. May request changes or ask questions
3. Make requested changes and push to same branch
4. Once approved, PR will be merged

## Community Guidelines

- Be respectful and constructive
- Help others when you can
- Give credit where it's due
- Focus on the code, not the person

## Questions?

- Open an [issue](https://github.com/Machine-Shop-Suite/3D-Printing-Quote-Engine-Desktop/issues)
- Email: burstneuron1729@gmail.com

Thank you for contributing! 🎉
