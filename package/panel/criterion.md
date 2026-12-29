# Criterion review: shapley-network-design-pos-three-players

context: subagent

confirmed_scope: The explicit three-player undirected Shapley network design instance in instance.json (sha256 ae9f3dfce5b1e89ad235e869a805a241ee425ecffc27ce40e6bb3cd9116d5fdd) has a unique pure Nash equilibrium of cost 1576257 and a minimum social cost of 999999 over all 150 profiles of simple paths, so its price of stability is exactly 525419/333333, which is strictly greater than 1769/1126 and than 1451/922, the largest three-player lower bound found in the sources searched on 2026-12-29.

## Criterion

The claim is for the full success criterion. The wording quoted in CLAIM.md matches the public target page for shapley-network-design-pos-three-players in elder-plinius/V3R1T4S. The definitions quoted from DisserFeldmannKlimmMihalak15.pdf match that paper, and the bundled PDF is byte-identical to the copy served at the recorded status URL.

## Clause-by-clause check

- Explicit instance, exactly three players: met. instance.json lists three source-target pairs, (2,0), (5,1) and (4,0). Its hash matches instance.sha256.
- Undirected graph with positive rational edge costs: met. There are 6 vertices and 8 edges, with no parallel edges or loops. All costs are positive integers, which also fits the paper's "positive edge-costs c_e in N".
- Every simple path listed: met. The players have 5, 6 and 5 simple paths. I read "listed" as enumerated by the computation, which is how the target's checking instructions put it. The package does not print the full path lists.
- Every profile evaluated exactly: met. All 150 profiles are evaluated.
- Nash test against all simple paths of the deviating player: met.
- Optimum is the minimum social cost over all profiles: met. The minimum is 999999, with paths 2-5-3-4-1-0, 5-3-4-1 and 4-1-0.
- Exact ratio: met. The only equilibrium costs 1576257, with paths 2-0, 5-3-1 and 4-0. 1576257/999999 reduces to 525419/333333 (about 1.57626).
- Strictly greater than 1769/1126: met.
- Two independently written checkers agree: met. verify.py uses depth-first enumeration and Fraction cost shares. verify2.py tests every edge subset and uses the Rosenthal potential in scaled integers. I cannot verify authorship independence from the files, but the two implementations are structurally different, and a third checker I wrote myself agrees. All three recorded outputs reproduce exactly.

## Hidden quantifiers and stretched definitions

- Price of stability versus price of anarchy: every profile is tested, and only one equilibrium exists, so the cheapest equilibrium is unambiguous. The potential-optimal value is the same, but the claim rests on the ordinary price of stability.
- Potential shortcut in verify2.py: Shapley network design is an exact potential game, so comparing potentials over all of a player's paths is equivalent to the Nash test. verify.py and my checker also apply the direct cost-share test.
- Ties: the equilibrium is strict. The cheapest unilateral deviation costs 39/2 more.
- Shared terminal: players 1 and 3 both end at vertex 0. The criterion does not require distinct terminals, and the 1769/1126 instance shares a terminal in the same way.
- Directed graphs, weighted players, mixed equilibria and non-simple walks are not involved.
- The value lies below the known upper bound 286/175.

## Null and control checks

This is an exact existential result, so no statistical null model applies. As controls, verify.py reproduces 1769/1126 with a unique equilibrium, reproduces the LAIF instance 7253141/4610000, gives price of stability 1 for the potential-optimal family of Fig. 2(a) while its potential-optimal ratio approaches 286/175, and gives 1 on a trivial negative case.

## Comparison with published three-player lower bounds

- 74/48 (Christodoulou et al.) and the multicast and broadcast values of Bilò and Bove (2011) are lower.
- 1769/1126 (Disser et al. 2015) is lower.
- 1451/922 (ssenge/LAIF, posted 2026-11-21, a supremum of a family) and its explicit instance 7253141/4610000 are lower. I treated this public repository result as a bar.
- 118/75 is in an open, unmerged pull request (elder-plinius/V3R1T4S #820). It would not count as a bar, and it is lower anyway. I found no merged claim for this target.

I went through the works citing Disser et al. 2015 listed by Semantic Scholar. The most relevant, Mamageishvili, Mihalák and Montemezzani (IJGT 2018), still points to Disser et al. and Bilò and Bove for three players. I also searched arXiv, the web and GitHub. Recent work such as arXiv:2612.09624, arXiv:2612.04364 and tomato414941/truth-mines #437 concerns asymptotic bounds or instances with more than three players. Larger values for more than three players, such as 348/155, exceed the three-player maximum H_3 = 11/6 and are not three-player bounds. I found no three-player lower bound at or above 525419/333333. As with any literature search, this covers only the sources I could reach.

## Non-subsumption

The instance was derived from the topology of Fig. 2(b), but it adds a vertex and strictly exceeds every earlier three-player value I found. The criterion sets no minimum margin and does not require a new construction idea. This is a genuine full win, so the partial win is not needed.

## Limits

The result is one instance and therefore a lower bound. It says nothing about the supremum over all three-player games.

pass: true
