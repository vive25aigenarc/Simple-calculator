#!/usr/bin/env bash
set -euo pipefail

echo "starting venv"
python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

echo "running calculator"
clear
python app.py