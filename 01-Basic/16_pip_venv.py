"""Virtual environment (.venv) inspection and dependency management commands."""

import sys

in_venv = sys.prefix != sys.base_prefix
print(f"Python version:      {sys.version.split()[0]}")
print(f"Running inside venv: {in_venv}")

print("\n--- Useful Terminal Commands ---")
print(r"Create venv:          python -m venv .venv")
print(r"Activate (Windows):   .venv\Scripts\activate")
print(r"Activate (Mac/Linux): source .venv/bin/activate")
print(r"Install a library:    pip install requests")
print(r"Save packages list:   pip freeze > requirements.txt")
print(r"Install from file:   pip install -r requirements.txt")

try:
    import requests
    print(f"\nrequests is installed (v{requests.__version__})")
except ImportError:
    print("\nrequests is not installed yet. Run: pip install requests")