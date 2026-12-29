# How we found it (contributor text, unverified)

The brief was to find an explicit three-player undirected Shapley network design instance whose price of stability exceeds every known three-player lower bound. The status source, Disser et al. 2015, gives 1769/1126. The strongest known value was 1451/922, a supremum published in ssenge/LAIF, so the preregistered bar was strictly above 1451/922.

What did not work: re-optimising costs on the original five-vertex topology stopped at 1451/922. Starting from Fig. 2(a) of Disser et al. did not give a better ordinary price of stability. Simulated annealing and random five-vertex graphs stayed below the LAIF value. Later neighbourhood, beam and mixed-integer searches around the discovered instance found no further gain.

What worked: an evolutionary search over topology mutations, with a linear program to re-optimise edge costs, seeded from Fig. 2(b) of Disser et al. with the LAIF costs. A split of one player's starting vertex produced a six-vertex topology. After converting the costs to integers, one edge turned out to be removable without changing the ratio. The resulting instance has six vertices and eight edges.
