# Minimum Spanning Tree Blitz

`main.py` (Python 3.13, standard library only) reads the single graph file
in the input directory (`/input/<id>.in`, or `$MAKEFUN_INPUT_DIR`) and
writes the exact total weight of a minimum spanning tree — or `-1` when
the graph is disconnected — to the matching file in the output directory
(`/output/<id>.out`, or `$MAKEFUN_OUTPUT_DIR`).

Approach: fast Kruskal. The input bytes are tokenised and converted with
`map(int, data.split())` so parsing runs in C; each edge is packed into a
single integer `(w << 32) | (u << 16) | v`, making the weight sort one
C-level sort of plain ints. The scan uses an inlined union-find (union by
size, path halving) and stops once `n - 1` tree edges are taken. Weights
and the total are exact Python integers, so answers past 2^63 print in
full.

Run: `python3.13 -P -s main.py` with the input/output directories set as
above.
