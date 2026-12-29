# Three-player Shapley network design: price of stability 525419/333333

**Author:** lordmaster (mithril-logic)

## What
The explicit three-player undirected Shapley network design instance in [`package/object/instance.json`](package/object/instance.json) (sha256 ae9f3dfce5b1e89ad235e869a805a241ee425ecffc27ce40e6bb3cd9116d5fdd) has a unique pure Nash equilibrium of cost 1576257 and a minimum social cost of 999999 over all 150 profiles of simple paths, so its price of stability is exactly 525419/333333, which is strictly greater than 1769/1126 and than 1451/922, the largest three-player lower bound found in the sources searched on 2026-12-29.

## Check it yourself

Python 3, standard library only.

```sh
git clone https://github.com/mithril-logic/shapley-network-design-three-players-pos
cd shapley-network-design-three-players-pos
python3 scripts/reproduce.py --figures
```

Expected last line: `PASS`.

The checker verifies the SHA-256 checksums, runs calibration cases, and enumerates every simple path, every strategy profile and every unilateral deviation using exact rational arithmetic.

Review notes are in `package/panel/`.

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

## License

Code is MIT. Text and data are CC BY 4.0. See `LICENSE` and `LICENSE-CC-BY-4.0.txt`.
