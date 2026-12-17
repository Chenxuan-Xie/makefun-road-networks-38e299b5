import os
from _heapq import heappop, heappush

# Roads are packed into one int, (v << 20) | w (w <= 1_000_000 < 2**20),
# and heap entries into one int, (distance << 13) | node (node < 5000
# < 2**13), so the hot loops compare and unpack plain ints instead of
# building tuples.  _heapq is the C heap behind heapq, imported
# directly to skip compiling the heapq module on every run.
#
# A dense map (few nodes, far more roads than node pairs) instead
# keeps only the shortest road for each pair in a matrix and runs the
# O(N**2) form of Dijkstra with no heap: building the matrix touches
# each road once, as building adjacency lists would, but the search
# then scans N**2 matrix entries rather than every parallel road.


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    i = 1
    out = []
    append = out.append
    push = heappush
    pop = heappop
    inf = 1 << 62
    for _ in range(nums[0]):
        n = nums[i]
        m = nums[i + 1]
        s = nums[i + 2]
        i += 3
        hubs = nums[i:i + s]
        i += s
        dist = [inf] * n
        for h in hubs:
            dist[h] = 0
        reached = 0
        total = 0
        if n <= 160 and m > n * n:
            mat = [[inf] * n for _ in range(n)]
            for _ in range(m):
                row = mat[nums[i]]
                v = nums[i + 1]
                w = nums[i + 2]
                if w < row[v]:
                    row[v] = w
                i += 3
            pending = dist[:]
            for _ in range(n):
                d = min(pending)
                if d == inf:
                    break
                u = pending.index(d)
                pending[u] = inf
                reached += 1
                total += d
                for v, w in enumerate(mat[u]):
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        pending[v] = nd
        else:
            adj = [[] for _ in range(n)]
            for _ in range(m):
                adj[nums[i]].append((nums[i + 1] << 20) | nums[i + 2])
                i += 3
            heap = list(hubs)
            # Hub entries are all distance 0, so the list is a heap.
            while heap:
                entry = pop(heap)
                u = entry & 8191
                d = entry >> 13
                if d != dist[u]:
                    continue
                reached += 1
                total += d
                for e in adj[u]:
                    v = e >> 20
                    nd = d + (e & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 13) | v)
        append(f"{reached} {total}")
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(out))
        if out:
            f.write("\n")


main()
