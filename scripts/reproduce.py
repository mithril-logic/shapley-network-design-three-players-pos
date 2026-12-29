#!/usr/bin/env python3
import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--figures", action="store_true", help="Accepted for compatibility; this repository has no figures.")
parser.parse_args()
root = Path(__file__).resolve().parent.parent / "package"
for line in (root / "SHA256SUMS").read_text().splitlines():
    if not line.strip():
        continue
    digest, name = line.split(None, 1)
    name = name.lstrip("*")
    actual = hashlib.sha256((root / name).read_bytes()).hexdigest()
    if actual != digest:
        sys.exit(f"Checksum mismatch: {name}")
sys.exit(subprocess.call([sys.executable, "-B", str(root / "verify-it-yourself" / "verify.py")], cwd=root))
