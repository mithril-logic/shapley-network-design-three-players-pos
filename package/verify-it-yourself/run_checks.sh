#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
cd "$(dirname "$0")/.." || { echo FAIL; exit 1; }
python3 -B verify-it-yourself/verify.py
