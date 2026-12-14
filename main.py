import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))

    n, m = nums[0], nums[1]
    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        # Pack each edge into one int: weight in the high bits, then the
        # two endpoints (each < 65536), so a plain int sort orders by
        # weight with exact integer arithmetic throughout.
        edges = [
            (w << 32) | (u << 16) | v
            for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])
            if u != v
        ]
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        need = n - 1
        taken = 0
        total = 0
        for e in edges:
            u = (e >> 16) & 0xFFFF
            v = e & 0xFFFF
            if parent[u] == parent[v]:
                continue
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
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

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(str(answer) + "\n")


main()
