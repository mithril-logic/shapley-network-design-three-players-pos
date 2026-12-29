# Reproduce verdict: shapley-network-design-pos-three-players

context: subagent

## Definition used

From CLAIM.md, checked against Section 1 of DisserFeldmannKlimmMihalak15.pdf (Disser, Feldmann, Klimm, Mihalák, TCS 562 (2015) 557-564):

> "The Shapley network design game is played by k players on a graph G = (V, E) with positive edge-costs c_e in N. Each player i in {1, 2, ..., k} has a source-target pair s_i, t_i in V of vertices that she needs to connect with a simple path in G. The choice of such a path is called a strategy of the player, and a collection consisting of one strategy for each player is called a strategy profile. The cost c_e of every edge e is shared equally among the players using it."
> "A Nash equilibrium of a Shapley network design game is a strategy profile in which no player i can switch to an s_i-t_i path that yields her a smaller individual cost."
> "Denoting by N the set of all Nash equilibria and by O an (optimal) strategy profile that minimizes the social cost of a game, the price of stability of the game is defined as the ratio min_{N in N} cost(N)/cost(O)."

The quotes match the paper apart from typographic transcription. The paper defines social cost as the sum of all players' individual costs. That equals the sum of the costs of the edges used by at least one player, which is the form CLAIM.md gives. My checker asserted this equality on every profile.

## Independent checker

I wrote my own checker from this definition before opening verify.py or verify2.py. It enumerates all simple paths by depth-first search and cross-checks that set against a brute-force test of all 2^8 edge subsets. It then evaluates every strategy profile in exact rational arithmetic (Python fractions.Fraction) and tests every unilateral deviation of every player to every one of that player's simple paths. The enumeration is exhaustive, not sampled.

## Results

- Files: every file listed in CLAIM.md is present. The SHA-256 of instance.json matches instance.sha256 and CLAIM.md. The SHA-256 of the PDF matches CLAIM.md.
- Instance: 6 vertices and 8 undirected edges, with no loops or parallel edges. All costs are positive integers. There are exactly 3 source-target pairs. The edges and players listed in CLAIM.md match instance.json.
- Simple paths per player: 5, 6, 5. Profiles evaluated: 150.
- Social optimum: 999999, unique. Player (2,0) takes 2-5-3-4-1-0, player (5,1) takes 5-3-4-1, player (4,0) takes 4-1-0. Sum: 76336 + 93751 + 196317 + 343514 + 290081 = 999999.
- Equilibria: exactly one, cost 1576257. Player (2,0) takes 2-0 (480896), player (5,1) takes 5-3-1 (535404), player (4,0) takes 4-0 (559957). Sum: 1576257.
- The equilibrium is strict. The smallest cost increase from any deviation is 118611, 71461 and 39/2 for the three players respectively.
- Price of stability: 1576257/999999 = 525419/333333 (about 1.57626).
- It exceeds 1769/1126 (525419*1126 = 591621794 > 1769*333333 = 589666077) and 1451/922 (525419*922 = 484436318 > 1451*333333 = 483666183). It also exceeds 7253141/4610000 and 118/75, and it lies below the upper bound 286/175.
- The unique equilibrium is also the unique global minimizer of the Rosenthal potential, so the potential-optimal price of stability reported by verify.py is the same value.

## Calibration and source claims

- Section 4 and Fig. 2(b) of the PDF give the lower bound 1769/1126, and Section 4 gives the upper bound 286/175. The costs in the self-test of verify.py match Fig. 2(a) and Fig. 2(b). My checker reproduces 1769/1126 with a unique equilibrium.
- The LAIF README (posted 2026-11-21) states 1451/922 as a supremum and 7253141/4610000 for an explicit instance. My checker reproduces the explicit instance and the stated family value at epsilon = 1e-6.
- Pull request 820 is open and unmerged. My checker reproduces its 118/75.
- Collapsing the edge 3-5 recovers the topology and terminals of Fig. 2(b) under the vertex mapping given in CLAIM.md. I did not try to verify the history of the search that produced the instance.

## Author checkers and determinism

- I ran the commands in REPRODUCE.md in a clean environment with three different PYTHONHASHSEED values. Every run matched verify_selftest.txt, verify_output.txt and verify2_output.txt byte for byte. The expected outputs in REPRODUCE.md match those files.
- verify.py uses depth-first enumeration and exact fractions. verify2.py uses edge-subset enumeration and exact integer potential arithmetic. The two use different methods and agree with each other and with my checker. Whether they were authored independently cannot be established from the files alone.

## Other published three-player lower bounds

The success criterion quoted in CLAIM.md matches the public bank entry verbatim. I reviewed the 15 citing works listed by Semantic Scholar for Disser et al., an arXiv search, web searches and GitHub pull-request searches. The recent work I found (arXiv:2612.09624, arXiv:2612.04364, Hexagon 2612.03959v1) concerns asymptotic upper bounds. The larger lower bounds (348/155, and the above-7/3 construction in tomato414941/truth-mines) need more than three players. I found no three-player lower bound at or above 525419/333333. As with any literature search, this cannot prove that none exists.

## Conclusion

Every property and the claimed value were reproduced exactly.

pass: true
