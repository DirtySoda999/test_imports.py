#!/usr/bin/env python3

import sys

print("Python version:", sys.version)
print("Testing imports...")

try:
    import matplotlib
    print("✓ matplotlib", matplotlib.__version__)
except ImportError as e:
    print("✗ matplotlib:", e)

try:
    import numpy
    print("✓ numpy", numpy.__version__)
except ImportError as e:
    print("✗ numpy:", e)

try:
    from gta_ymap_parser import YMAPParser
    print("✓ gta_ymap_parser")
except ImportError as e:
    print("✗ gta_ymap_parser:", e)

try:
    from ymap_editor import YMAPEditor
    print("✓ ymap_editor")
except ImportError as e:
    print("✗ ymap_editor:", e)

try:
    from prop_browser import PropBrowser
    print("✓ prop_browser")
except ImportError as e:
    print("✗ prop_browser:", e)

print("\nAll tests completed.")