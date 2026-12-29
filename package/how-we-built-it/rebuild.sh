#!/bin/sh
# Rebuild the object from the saved search candidate. Run from the package folder.
set -eu
[ -n "$PYTHON" ] || PYTHON=python3
PKG=$(pwd)
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT INT TERM
mkdir -p "$WORK/attempts/solver" "$WORK/attempts/campaign"
cp "$PKG/how-we-built-it/checker.py" "$WORK/"
cp -R "$PKG/how-we-built-it/attempts/solver/." "$WORK/attempts/solver/"
cd "$WORK/attempts/solver"
PYTHONDONTWRITEBYTECODE=1 $PYTHON code/final.py
PYTHONDONTWRITEBYTECODE=1 $PYTHON code/prune.py
cmp pruned.json "$PKG/object/instance.json"
echo "rebuilt object is identical"
