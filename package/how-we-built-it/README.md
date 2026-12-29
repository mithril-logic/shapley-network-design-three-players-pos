# How we built it

- `PREREG.md`: preregistration written before the search. No null test was required because the claim is one explicit instance checked exactly.
- `CLAIM.md`: the claim as given to the panel. It refers to the source paper `DisserFeldmannKlimmMihalak15.pdf`, which is not redistributed here; see `the-record-we-beat/README.md`.
- `checker.py`, `attempts/solver/code/`: the discovery code, unchanged, in the same relative layout as the original run. `lp.py` optimises costs for fixed topologies; `search.py` mutates topologies; `final.py` turns a candidate into integer costs; `prune.py` removes the redundant edge 5-1; `exact.py` is the earlier conversion script.
- `attempts/solver/canon2.json`: the saved checkpoint of the search run that found the topology. `attempts/solver/cand1.json`: the candidate. `final.out`, `prune.out`, `calib.out`: saved outputs.
- `verification/`: the two checkers used during the run and their saved outputs.
- `requirements.txt`: pinned dependencies of the search code. Verification needs only the Python standard library.

The original searches ran from `attempts/solver/`. The original command lines for launching them were not saved. The search found its topology in the run recorded as `canon2`, after 373 mutations. A rerun during packaging with `python3 code/search.py canon 2 15 canon2.json` reached the same value at the same mutation count, and converting that result rebuilt a byte-identical object.

## Rebuild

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
