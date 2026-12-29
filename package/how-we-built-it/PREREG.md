# PREREG 2026-12-29T09:25:44Z

## Criterion (verbatim)
CONFIRMED: an explicit instance with exactly three players (undirected graph, positive rational edge costs, three source-target pairs) whose price of stability is strictly greater than 1769/1126, computed exactly: every simple path for every player is listed, every strategy profile is evaluated with exact rational cost shares, every profile is tested for the Nash condition against all of the deviating player's simple paths, the optimum is the minimum social cost over all profiles, and the ratio (cheapest equilibrium cost) / (optimum) is reported as an exact fraction. Two independently written checkers must agree, and the value must exceed every 3-player lower bound published at verification time (search for papers citing Disser et al. 2015). Values in unmerged pull requests are not bars.

## Judge
checker.py (exact Fractions, all simple paths, all profiles, all unilateral deviations), plus a second independently written exact checker for any claim.

## Threshold
Exact PoS strictly greater than 1451/922 (the LAIF supremum of 2026-11-21, which also exceeds 1769/1126, 118/75 and 7253141/4610000). The instance must have strictly positive rational costs. Floating-point LP values are screening only; a closed-LP value above the bar is not a result until an explicit instance passes the exact checker.
p1 is not pursued.

null_test: not needed because the claim would be one explicit instance checked by a deterministic exact checker against a fixed bar
