#!/usr/bin/env python3
"""Second, independent exact checker. Paths are found by testing every edge subset
for being a simple s-t path; equilibria are found via the Rosenthal potential
(a deviation is profitable iff it lowers the potential). Integer arithmetic, scale 6*lcm."""
import json, sys, math
from fractions import Fraction

def main(fn):
    d = json.load(open(fn))
    raw = [Fraction(str(e[2])) for e in d["edges"]]
    assert len(d["players"]) == 3 and all(x > 0 for x in raw)
    den = 1
    for x in raw: den = den*x.denominator//math.gcd(den, x.denominator)
    w = [int(x*den) for x in raw]
    ends = [(e[0], e[1]) for e in d["edges"]]
    m = len(w)
    def is_path(mask, s, t):
        nb = {}
        for i in range(m):
            if mask >> i & 1:
                a, b = ends[i]; nb.setdefault(a, []).append(b); nb.setdefault(b, []).append(a)
        if s == t or len(nb.get(s, [])) != 1 or len(nb.get(t, [])) != 1: return False
        if any(len(v) != 2 for k, v in nb.items() if k not in (s, t)): return False
        seen, st = {s}, [s]
        while st:
            for v in nb[st.pop()]:
                if v not in seen: seen.add(v); st.append(v)
        return len(seen) == len(nb)
    S = [[mk for mk in range(1, 1 << m) if is_path(mk, s, t)] for s, t in d["players"]]
    H6 = (0, 6, 9, 11)
    def val(a, b, c):
        cost = pot = 0; u = a | b | c
        while u:
            low = u & -u; u ^= low; i = low.bit_length()-1
            k = (a & low > 0) + (b & low > 0) + (c & low > 0)
            cost += w[i]; pot += w[i]*H6[k]
        return cost, pot
    tab = {(a, b, c): val(a, b, c) for a in S[0] for b in S[1] for c in S[2]}
    lo = [{}, {}, {}]
    for (a, b, c), (_, p) in tab.items():
        for i, key in enumerate(((b, c), (a, c), (a, b))):
            if key not in lo[i] or p < lo[i][key]: lo[i][key] = p
    opt = min(v[0] for v in tab.values())
    eq = sorted((v[0], k) for k, v in tab.items()
                if v[1] == lo[0][(k[1], k[2])] and v[1] == lo[1][(k[0], k[2])] and v[1] == lo[2][(k[0], k[1])])
    r = Fraction(eq[0][0], opt)
    print("paths per player:", [len(x) for x in S], "profiles:", len(tab))
    print("optimum:", Fraction(opt, den)); print("cheapest equilibrium:", Fraction(eq[0][0], den))
    print("number of equilibria:", len(eq))
    for k in eq[0][1]: print("  path:", [ends[i] for i in range(m) if k >> i & 1])
    print("price of stability:", r)
    print("exceeds 1769/1126:", r > Fraction(1769, 1126), " exceeds 1451/922:", r > Fraction(1451, 922))
main(sys.argv[1])
