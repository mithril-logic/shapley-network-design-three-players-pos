# Claim

target id: shapley-network-design-pos-three-players
scope: full success criterion

## Claim
The three-player undirected Shapley network design instance in instance.json (6 vertices, 8 edges with positive integer costs; sha256 ae9f3dfce5b1e89ad235e869a805a241ee425ecffc27ce40e6bb3cd9116d5fdd) has exactly one pure Nash equilibrium, of cost 1576257, a social optimum of cost 999999, and an exact price of stability of 525419/333333, which is strictly greater than 1769/1126 and than 1451/922.

## Success criterion (verbatim from bank/targets.json)
CONFIRMED: an explicit instance with exactly three players (undirected graph, positive rational edge costs, three source-target pairs) whose price of stability is strictly greater than 1769/1126, computed exactly: every simple path for every player is listed, every strategy profile is evaluated with exact rational cost shares, every profile is tested for the Nash condition against all of the deviating player's simple paths, the optimum is the minimum social cost over all profiles, and the ratio (cheapest equilibrium cost) / (optimum) is reported as an exact fraction. Two independently written checkers must agree, and the value must exceed every 3-player lower bound published at verification time (search for papers citing Disser et al. 2015). Values in unmerged pull requests are not bars.

## Definition (Disser, Feldmann, Klimm, Mihalák, TCS 562 (2015) 557-564, Section 1)
"The Shapley network design game is played by k players on a graph G = (V, E) with positive edge-costs c_e in N. Each player i in {1, 2, ..., k} has a source-target pair s_i, t_i in V of vertices that she needs to connect with a simple path in G. The choice of such a path is called a strategy of the player, and a collection consisting of one strategy for each player is called a strategy profile. The cost c_e of every edge e is shared equally among the players using it."
"A Nash equilibrium of a Shapley network design game is a strategy profile in which no player i can switch to an s_i-t_i path that yields her a smaller individual cost."
"Denoting by N the set of all Nash equilibria and by O an (optimal) strategy profile that minimizes the social cost of a game, the price of stability of the game is defined as the ratio min_{N in N} cost(N)/cost(O)."
The social cost of a profile is the sum of the costs of the edges used by at least one player.

## Instance format
instance.json: "edges" is a list of [u, v, cost] undirected edges; "players" is a list of [source, target].
- 0-1: 290081
- 0-2: 480896
- 0-4: 559957
- 1-3: 441653
- 1-4: 343514
- 5-2: 76336
- 3-4: 196317
- 3-5: 93751
Players: (2, 0), (5, 1), (4, 0)

## Status source record
url: https://www2.mathematik.tu-darmstadt.de/%7Edisser/pdfs/DisserFeldmannKlimmMihalak15.pdf
fetched: 2026-12-29T09:23:35Z
http: 200
file: DisserFeldmannKlimmMihalak15.pdf
sha256: f234f8fa4f9a82a7babf0c583ea54f006a4172a36cdd26c38b962634b448a92f
value read: lower bound 1769/1126 for three players (Section 4, Fig. 2(b)); upper bound 286/175.

## Other known three-player lower bounds
- 1451/922 (supremum of a family) and 7253141/4610000 (explicit instance), on the 5-vertex topology of Fig. 2(b): https://github.com/ssenge/LAIF/tree/main/laif/shapley-network-design-three-players (posted 2026-11-21).
- 118/75 on the same topology: open pull request https://github.com/elder-plinius/V3R1T4S/pull/820.

## Provenance
The search that produced this instance was seeded from the 5-vertex topology of Disser et al. Fig. 2(b) with the costs of the LAIF 1451/922 family. In the instance, vertices 0, 1, 2, 4 correspond to t1=t3, t2, s1, s3 of Fig. 2(b); the former vertex s2 is replaced by two vertices, 3 and 5, joined by an edge, and the second player's source is vertex 5.

## Files
instance.json, instance.sha256, verify.py (depth-first path enumeration, exact Fractions), verify2.py (independent: edge-subset path test, integer potential arithmetic), verify_selftest.txt, verify_output.txt, verify2_output.txt, DisserFeldmannKlimmMihalak15.pdf, REPRODUCE.md.

## Credit
- Y. Disser, A. E. Feldmann, M. Klimm, M. Mihalák, TCS 562 (2015), https://arxiv.org/abs/1211.2090
- V. Bilò, R. Bove, J. Interconnection Networks 12 (2011), https://doi.org/10.1142/s0219265911002824
- E. Anshelevich et al., SIAM J. Comput. 38 (2008)
- ssenge/LAIF, https://github.com/ssenge/LAIF/tree/main/laif/shapley-network-design-three-players
