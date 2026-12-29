#!/usr/bin/env python3
"""Standalone exact check of one three-player undirected Shapley network design game.

Definition: each player chooses a simple path between its source and target.
Each edge's positive cost is split equally among the players using that edge.
A profile is a pure Nash equilibrium if no player can unilaterally change to
another simple path and pay strictly less. The price of stability is the cost
of the cheapest equilibrium divided by the minimum social cost of any profile.
Python standard library only.
"""
import hashlib
import itertools
import json
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

EXPECTED = "ae9f3dfce5b1e89ad235e869a805a241ee425ecffc27ce40e6bb3cd9116d5fdd"

def require(condition, message):
    if not condition:
        raise ValueError(message)

def simple_paths(edges, s, t):
    result = []
    def walk(v, visited, used):
        if v == t:
            result.append(tuple(used))
            return
        for i, (a, b, _) in enumerate(edges):
            if v == a or v == b:
                w = b if v == a else a
                if w not in visited:
                    walk(w, visited | {w}, used + [i])
    walk(s, {s}, [])
    return result

def analyse(data):
    edges = [(a, b, Fraction(str(c))) for a, b, c in data["edges"]]
    players = data["players"]
    require(all(isinstance(a, int) and isinstance(b, int) and a != b for a, b, _ in edges), "invalid edge")
    require(len({frozenset((a, b)) for a, b, _ in edges}) == len(edges), "parallel edges")
    require(all(c > 0 for _, _, c in edges), "edge costs must be positive")
    choices = [simple_paths(edges, s, t) for s, t in players]
    require(all(choices), "a player has no path")

    def player_cost(profile, i, path):
        usage = Counter()
        usage.update(path)
        for j, other in enumerate(profile):
            if j != i:
                usage.update(choices[j][other])
        return sum((edges[e][2] / usage[e] for e in path), Fraction(0))

    def social(profile):
        used = set()
        for i, p in enumerate(profile):
            used.update(choices[i][p])
        return sum((edges[e][2] for e in used), Fraction(0))

    optimum = None
    optimals = []
    equilibria = []
    count = 0
    for profile in itertools.product(*[range(len(c)) for c in choices]):
        count += 1
        cost = social(profile)
        if optimum is None or cost < optimum:
            optimum, optimals = cost, [profile]
        elif cost == optimum:
            optimals.append(profile)
        stable = True
        for i in range(len(players)):
            current = player_cost(profile, i, choices[i][profile[i]])
            if any(player_cost(profile, i, alt) < current for alt in choices[i]):
                stable = False
                break
        if stable:
            equilibria.append((cost, profile))
    require(equilibria, "no equilibrium")
    cheapest = min(c for c, _ in equilibria)

    def vertices(i, path_index):
        v = players[i][0]
        out = [v]
        for e in choices[i][path_index]:
            a, b, _ = edges[e]
            v = b if v == a else a
            out.append(v)
        return "-".join(map(str, out))

    return {
        "paths": [len(c) for c in choices],
        "profiles": count,
        "optimum": optimum,
        "optimal_paths": [[vertices(i, p) for i, p in enumerate(pr)] for pr in optimals],
        "cheapest": cheapest,
        "equilibria": len(equilibria),
        "equilibrium_paths": [[vertices(i, p) for i, p in enumerate(pr)] for _, pr in sorted(equilibria)],
        "pos": cheapest / optimum,
    }

def calibrated(costs):
    top = [(0, 1), (0, 2), (0, 4), (1, 3), (1, 4), (2, 3), (3, 4)]
    return {"edges": [[a, b, str(c)] for (a, b), c in zip(top, costs)],
            "players": [[2, 0], [3, 1], [4, 0]]}

def main():
    root = Path(__file__).resolve().parent.parent
    raw = (root / "object" / "instance.json").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    require(digest == EXPECTED, "object/instance.json SHA-256 mismatch")
    print("sha256 object/instance.json", digest, "OK")
    disser = analyse(calibrated([318, 549, 664, 556, 418, 113, 277]))
    require(disser["pos"] == Fraction(1769, 1126) and disser["equilibria"] == 1, "Disser calibration failed")
    print("calibration, Disser et al. 2015:", disser["pos"])
    laif = analyse(calibrated([2600048, 4499232, 5447902, 4559148, 3420744, 920556, 2278652]))
    require(laif["pos"] == Fraction(7253141, 4610000) and laif["equilibria"] == 1, "LAIF calibration failed")
    print("calibration, ssenge/LAIF:", laif["pos"])
    negative = analyse({"edges": [[0, 1, "1"], [1, 2, "5"], [0, 2, "5"]],
                        "players": [[0, 1], [0, 1], [0, 1]]})
    require(negative["pos"] == 1, "negative control failed")
    print("negative control:", negative["pos"])

    data = json.loads(raw)
    vs = {v for a, b, _ in data["edges"] for v in (a, b)}
    require(len(data["players"]) == 3 and len(vs) == 6 and len(data["edges"]) == 8, "unexpected size")
    r = analyse(data)
    print("simple paths per player:", r["paths"], "profiles:", r["profiles"])
    print("minimum social cost:", r["optimum"])
    for paths in r["optimal_paths"]:
        print("  optimal paths:", ", ".join(paths))
    print("number of pure Nash equilibria:", r["equilibria"])
    print("cheapest equilibrium cost:", r["cheapest"])
    for paths in r["equilibrium_paths"]:
        print("  equilibrium paths:", ", ".join(paths))
    print("price of stability:", r["pos"])
    status = Fraction(1769, 1126)
    strongest = Fraction(1451, 922)
    print("status source value 1769/1126 exceeded:", r["pos"] > status)
    print("strongest known value 1451/922 (ssenge/LAIF) exceeded:", r["pos"] > strongest)
    require(r["paths"] == [5, 6, 5] and r["profiles"] == 150, "enumeration mismatch")
    require(r["optimum"] == 999999 and r["cheapest"] == 1576257 and r["equilibria"] == 1, "cost mismatch")
    require(r["pos"] == Fraction(525419, 333333), "ratio mismatch")
    require(r["pos"] > status and r["pos"] > strongest, "does not exceed the comparison values")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("error:", exc)
        print("FAIL")
        sys.exit(1)
    print("PASS")
