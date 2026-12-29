# Novelty review: shapley-network-design-pos-three-players

context: subagent

## Verdict

Novel. The instance in instance.json has price of stability 525419/333333 (about 1.576259). This strictly exceeds every three-player lower bound I found. The strongest is the supremum 1451/922 (about 1.573753), which the claim beats by 770135/307333026 (about 0.002506). The claim names its seed, and the trivial edits I tried on the published instances do not reach its value.

## Status source

- URL: https://www2.mathematik.tu-darmstadt.de/%7Edisser/pdfs/DisserFeldmannKlimmMihalak15.pdf
- Fetched once at 2026-12-29 09:35:37 UTC (Atlantic/Reykjavik). HTTP 200. The sha256 f234f8fa4f9a82a7babf0c583ea54f006a4172a36cdd26c38b962634b448a92f matches DisserFeldmannKlimmMihalak15.pdf.
- Value: 1769/1126. Section 4 says: "We can slightly improve this bound by presenting a game with three players whose price of stability is 1769/1126 ≈ 1.571." The upper bound quoted there is 286/175 (Bilò and Bove).

## Known values for the three-player cell

| Source | Value | Object |
|---|---|---|
| Christodoulou et al. 2009 | 74/48 ≈ 1.5417 | 5 vertices, 8 edges |
| Disser et al. 2015, Fig. 2(b) | 1769/1126 ≈ 1.57105 | 5 vertices, 7 edges |
| V3R1T4S PR #820 (open, so not a bar) | 118/75 ≈ 1.57333 | same topology, new costs |
| ssenge/LAIF, explicit instance | 7253141/4610000 ≈ 1.57335 | same topology, new costs |
| ssenge/LAIF, supremum of a family | 1451/922 ≈ 1.57375 | same topology, new costs |
| This claim | 525419/333333 ≈ 1.57626 | 6 vertices, 8 edges |

The LAIF result is at https://github.com/ssenge/LAIF/tree/main/laif/shapley-network-design-three-players (posted 2026-11-21). I ran verify2.py on instance.json and got one equilibrium of cost 1576257, optimum 999999 and ratio 525419/333333.

## Search

**V3R1T4S.** TROPHY_CASE.md has no entry for this problem. None of the 98 folders in known-knowns/ concerns it, and a code search for "price of stability" in the repository finds only the known-unknowns target. I searched open and closed pull requests and also scanned the 100 newest and the 100 most recently updated. The only relevant ones are #696 (the closed target proposal) and #820 (open, 118/75, no comments). The repository has no releases or tags.

**Literature.** I listed the works citing Disser et al. (10.1016/j.tcs.2014.10.037 and the CIAC 2013 version) in OpenAlex and OpenCitations, and those citing Bilò and Bove in OpenCitations. The only citing works from the last 24 months are the LAIF report and two 2026 preprints:
- arXiv:2612.04364 (Huang and Yuan), an O(log log n) upper bound for multicast games.
- arXiv:2612.09624 (Mamageishvili), asymptotic upper bounds. It still gives 348/155 as the best general lower bound.

Neither gives a three-player lower bound. The older citing papers I looked at (for example Mamageishvili, Mihalák and Montemezzani 2018) concern asymptotic upper bounds or other models. I also searched arXiv, Crossref (from December 2024), Zenodo and the general web. The other recent hit was https://hexagonmath.org/2612.03959v1, another asymptotic upper bound.

**Code.** GitHub code, repository, issue and pull request searches for the known fractions, the target id and related phrases found no other three-player record. In LAIF I checked the tree and the README table. Its other price-of-stability entries are about the myopic sequential variant, and it has no releases. The cslib-frontier witnesses and the truth-mines results are textbook examples, sequential variants or many-player constructions.

Limits: Semantic Scholar returned 429, and so did OpenAlex keyword search (the OpenAlex citation listing worked). I read most older citing papers only by title or abstract. GitHub code search covers only default branches.

## Neighbouring cells

- Two players: 4/3, which is tight.
- Many players: 12/7, 42/23, 348/155 and the truth-mines bound above 7/3 (PR #437). These come from large or recursive constructions. The 348/155 construction puts one player on every edge with parameters k ≥ 3 and t ≥ 2, so cutting it down to three players does not carry its value over. I found no published value for exactly four players.
- Potential-optimal price of stability for three players: 286/175. The Fig. 2(a) instance has ordinary price of stability 1.
- Directed graphs (H_3) and sequential variants are different models.

## Seed and trivial edits

CLAIM.md names the seed: the Fig. 2(b) topology with the costs of the LAIF family.

The new object keeps the same overall pattern. In equilibrium each player takes its own route, and the optimum uses the other edges. What changes is the topology. The former vertex s2 is split into vertices 3 and 5 joined by an edge, and player 2 starts at 5. The new edge 3–5 carries one player in equilibrium and two in the optimum. The adjacent edge 1–3 is used only in equilibrium and 5–2 only in the optimum. Subdividing an edge while leaving the terminals alone cannot do this, and neither can reweighting the five-vertex graph. I do not count this as one of the listed trivial edits.

I tested the listed edits. For polishing I used a linear program that keeps the equilibrium and the optimum fixed and keeps each cheaper profile out of equilibrium.
- Polishing the Disser, LAIF and PR #820 instances gives 1451/922 in each case. With a strict margin of 1e-6 the result checks out in exact arithmetic at about 1.573749. Changing the choice of blocking deviations did not improve on it.
- Polishing the Christodoulou instance gives about 1.5417.
- Deleting any one edge of the LAIF instance gives at most 1.33, or 1.40 after polishing.
- A sampled search over other equilibrium/optimum pairs on the five-vertex topology (64 pairs), over moving one terminal pair, and over the Fig. 2(a) topology found nothing above 1451/922.
- Contracting edge 3–5 of the claimed instance gives price of stability 1.
- Relabelling and symmetry leave the value unchanged. I know of no propagation rule for this problem.

These searches sample the space and do not prove that 1451/922 is the global maximum on five vertices. They do show that a local polish of the published instances stops there.

pass: true
