# Three-player Shapley network design: price of stability 525419/333333

## What
The explicit three-player undirected Shapley network design instance in instance.json (sha256 ae9f3dfce5b1e89ad235e869a805a241ee425ecffc27ce40e6bb3cd9116d5fdd) has a unique pure Nash equilibrium of cost 1576257 and a minimum social cost of 999999 over all 150 profiles of simple paths, so its price of stability is exactly 525419/333333, which is strictly greater than 1769/1126 and than 1451/922, the largest three-player lower bound found in the sources searched on 2026-12-29.

## Check it yourself
Run from this package folder (Python 3 standard library only, a few seconds on a laptop):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`.

The checker verifies the SHA-256 of `object/instance.json`, runs calibration cases, and enumerates every simple path, every strategy profile and every unilateral deviation in exact rational arithmetic. PROVED-HERE.

## Compared to
Cell: lower bound on the price of stability of undirected Shapley network design with exactly three players.

| Table or source | Cell | Value | URL | Fetch time (UTC) |
|---|---|---|---|---|
| Status source: Disser et al. 2015, Section 4, Fig. 2(b) | 3 players, lower bound | 1769/1126 ≈ 1.57105 | https://www2.mathematik.tu-darmstadt.de/%7Edisser/pdfs/DisserFeldmannKlimmMihalak15.pdf | 2026-12-29T09:35:37Z; packaging re-read 2026-12-29T09:42:59Z |
| Strongest known value found: ssenge/LAIF (2026-11-21) | 3 players, supremum of a family | 1451/922 ≈ 1.57375 | https://github.com/ssenge/LAIF/tree/main/laif/shapley-network-design-three-players | 2026-12-29T09:43:01Z |
| ssenge/LAIF, explicit instance | 3 players, lower bound | 7253141/4610000 ≈ 1.57335 | https://github.com/ssenge/LAIF/tree/main/laif/shapley-network-design-three-players | 2026-12-29T09:43:01Z |
| V3R1T4S pull request #820 (open, unmerged) | 3 players, lower bound | 118/75 ≈ 1.57333 | https://github.com/elder-plinius/V3R1T4S/pull/820 | reviewed by the panel on 2026-12-29 |

The status source gives 1769/1126. The strongest known three-player lower bound found is the ssenge/LAIF supremum 1451/922. This instance gives 525419/333333 ≈ 1.57626, which exceeds 1451/922 by 770135/307333026 ≈ 0.002506. It remains below the upper bound 286/175. INDEX.csv records the status source value; the LAIF value is recorded in `the-record-we-beat/README.md`.

## Not claimed
- The supremum of the price of stability over all three-player games is not claimed. This is one instance and gives a lower bound only.
- No improvement of the upper bound 286/175 is claimed.
- Nothing is claimed for other numbers of players, for directed graphs, or for other cost-sharing rules.
- The novelty search cannot prove that no other source contains an equal or larger value.

## Credits
- Y. Disser, A. E. Feldmann, M. Klimm, M. Mihalák, "Improving the H_k-bound on the price of stability in undirected Shapley network design games", Theoretical Computer Science 562 (2015) 557-564, https://arxiv.org/abs/1211.2090 . Fig. 2(b) is the seed topology.
- ssenge/LAIF, three-player network design result posted 2026-11-21, https://github.com/ssenge/LAIF/tree/main/laif/shapley-network-design-three-players . Its costs seeded the search, and its value was the strongest comparison.
- HindsightWise, V3R1T4S pull request #820, https://github.com/elder-plinius/V3R1T4S/pull/820
- V. Bilò, R. Bove, "Bounds on the price of stability of undirected network design games with three players", Journal of Interconnection Networks 12 (2011), https://doi.org/10.1142/s0219265911002824
- G. Christodoulou, C. Chung, K. Ligett, E. Pyrga, R. van Stee, "On the price of stability for undirected network design", WAOA 2009, as cited in https://arxiv.org/abs/1211.2090
- E. Anshelevich et al., "The price of stability for network design with fair cost allocation", SIAM Journal on Computing 38 (2008), as cited in https://arxiv.org/abs/1211.2090
- V3R1T4S target entry, https://github.com/elder-plinius/V3R1T4S
- The three V3R1T4S panel reviews in `panel/`.
