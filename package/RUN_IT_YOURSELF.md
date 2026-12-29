# Run it yourself

From this package folder in a fresh shell (Python 3, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```text
sha256 object/instance.json ae9f3dfce5b1e89ad235e869a805a241ee425ecffc27ce40e6bb3cd9116d5fdd OK
calibration, Disser et al. 2015: 1769/1126
calibration, ssenge/LAIF: 7253141/4610000
negative control: 1
simple paths per player: [5, 6, 5] profiles: 150
minimum social cost: 999999
  optimal paths: 2-5-3-4-1-0, 5-3-4-1, 4-1-0
number of pure Nash equilibria: 1
cheapest equilibrium cost: 1576257
  equilibrium paths: 2-0, 5-3-1, 4-0
price of stability: 525419/333333
status source value 1769/1126 exceeded: True
strongest known value 1451/922 (ssenge/LAIF) exceeded: True
PASS
```

The two checkers used during the run can also be run on the object:

```sh
python3 -B how-we-built-it/verification/verify.py
python3 -B how-we-built-it/verification/verify.py object/instance.json
python3 -B how-we-built-it/verification/verify2.py object/instance.json
```

Their expected outputs are `verify_selftest.txt`, `verify_output.txt` and `verify2_output.txt` in `how-we-built-it/verification/`.

## Rebuild the object

To rebuild from the saved search candidate without changing the package, start in the package folder and use a Python environment with the packages in `how-we-built-it/requirements.txt`:

```sh
python3 -m pip install -r how-we-built-it/requirements.txt
sh how-we-built-it/rebuild.sh
```

Set `PYTHON` to choose another interpreter. The last line should be `rebuilt object is identical`.

To rerun a search instead, start in the package folder and work in a separate copy:

```sh
WORK=$(mktemp -d)
mkdir -p "$WORK/attempts/solver" "$WORK/attempts/campaign"
cp how-we-built-it/checker.py "$WORK/"
cp how-we-built-it/attempts/solver/code/*.py "$WORK/attempts/solver/code/"
cd "$WORK/attempts/solver"
python3 code/lp.py
python3 code/search.py canon 2 15 canon2.json
cp canon2.json cand1.json
python3 code/final.py
python3 code/prune.py
```

`search.py` takes a mode, a random seed, a duration in seconds and an output file. It is a time-limited heuristic search, so a rerun may differ.
