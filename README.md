# Test Imports

## What It Is
A diagnostic tool that tests the availability and versions of Python libraries and local modules. Essential for troubleshooting development environments and verifying dependencies.

## What It Can Do
* Test standard Python libraries (matplotlib, numpy)
* Test local modules (gta_ymap_parser, ymap_editor, prop_browser)
* Display version information for successfully imported libraries
* Show clear error messages for missing dependencies
* Provide a quick health check for your Python environment
* Help identify missing packages before running other tools

## How To Use

### Basic Usage
```bash
python test_imports.py
```

### Requirements
* Python 3.6+
* No required dependencies (tests optional packages)

### What You'll See
```
Testing Python library imports...
✓ matplotlib: Successfully imported (version 3.x.x)
✓ numpy: Successfully imported (version 1.x.x)
✗ gta_ymap_parser: Import failed - No module named 'gta_ymap_parser'
✓ prop_browser: Successfully imported
✗ ymap_editor: Import failed - No module named 'ymap_editor'

Import test completed.
```

### Understanding Results
* ✓ Green checkmarks = Library is available and working
* ✗ Red X marks = Library is missing or has issues
* Version numbers shown when available
* Clear error messages explain what's missing

### What It Tests
**Standard Libraries:**
* matplotlib - For plotting and visualization
* numpy - For numerical computing

**Local Modules:**
* gta_ymap_parser - YMAP file parsing
* ymap_editor - Map editing functionality
* prop_browser - Prop selection interface

### Installing Missing Libraries
```bash
pip install matplotlib numpy
```

### Use Cases
* Before running other tools in this collection
* Setting up new development environments
* Troubleshooting import errors
* Verifying installations after updates
* Quick environment health check

### Tips
* Run this first when setting up the tool collection
* Use results to identify which packages need installation
* Local modules may not be available depending on your setup
* Some tools work without all dependencies
* Keep this handy for troubleshooting

### Troubleshooting
* If Python itself doesn't work, check your Python installation
* Missing pip? Install it with `python -m ensurepip`
* Permission errors? Try `pip install --user package_name`
* Virtual environment issues? Activate your environment first