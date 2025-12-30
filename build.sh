#!/usr/bin/env bash
set -euo pipefail

# Safe build script: creates a venv, installs requirements and runs PyInstaller
VENV_DIR=.venv

python3 -m venv "$VENV_DIR"
. "$VENV_DIR/bin/activate"
pip install --upgrade pip
pip install -r requirements.txt

# Build the CLI into a single executable (non-console)
pyinstaller --onefile --noconsole --name safe_downloader cli_safe.py

echo "Build complete: dist/safe_downloader"
