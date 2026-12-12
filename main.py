"""Minimum spanning tree total weight (or -1 if disconnected).

Fast Kruskal in pure Python:
- The whole input is split and converted with map(int, ...) so tokenising
  and integer parsing run in C.
- Each edge is packed into a single int, (w << 32) | (u << 16) | v
  (vertices are < 50000 < 2**16), so sorting the edges by weight is one
  C-level sort of plain ints with no tuple comparisons or key calls.
- Union-find uses union by size and path halving, inlined in the scan
  loop; an edge whose endpoints already share a parent pointer is in
  one tree and is skipped without a find. The scan stops as soon as
  n - 1 tree edges are taken.
Weights and the total are exact Python ints, so totals past 2**63 are
written in full.
"""

import os


def main():
    environ = os.environ
    input_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(input_dir + "/" + name, "rb") as f:
        data = f.read()

    it = map(int, data.split())
    n = next(it)
    m = next(it)
    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        need = n - 1
        taken = 0
        total = 0
        for e in edges:
            uv = e & 4294967295
            u = uv >> 16
            v = uv & 65535
            pu = parent[u]
            pv = parent[v]
            if pu == pv:
                # Same parent pointer (loops included): already one tree.
                continue
            ru = pu
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            parent[u] = ru
            rv = pv
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            parent[v] = rv
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += e >> 32
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(output_dir + "/" + out_name, "w") as f:
        f.write(str(answer) + "\n")


main()
