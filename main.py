"""Exact minimum spanning tree solver.

Reads one undirected weighted graph from /input/<id>.in and writes the
exact total weight of its minimum spanning tree (or -1 when the graph is
not connected) to /output/<id>.out.

Method: Kruskal's algorithm on exact Python integers, so weights up to
2**62 - 1 and totals past 2**63 stay exact. The union-find is iterative
with path halving and union by size, so a 50,000-vertex chain never
recurses. Loops, repeated edges and weight-0 edges are all handled: a
loop never joins two different components, and repeated edges simply
compete on weight like any other edge.
"""

import heapq
import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"
MASK17 = (1 << 17) - 1  # vertices number below 2**17 (at most 50,000)


def read_graph():
    """Return (case id, raw input bytes) for the single file in /input."""
    names = os.listdir(INPUT_DIR)
    name = next((x for x in names if x.endswith(".in")), names[0])
    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()
    stem = name[:-3] if name.endswith(".in") else name
    return stem, data


def mst_total(data):
    """Exact MST total weight of the graph in data, or -1 if disconnected."""
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        # A connected graph on n vertices needs at least n - 1 edges.
        return -1
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    if m > 8 * n:
        # Very dense graph: heapify once and pop only until the tree is
        # complete, instead of paying for a full sort of all the edges.
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        heapq.heapify(edges)
        pop = heapq.heappop
        while taken < need and edges:
            w, u, v = pop(edges)
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if ru != v:
                if size[ru] < size[v]:
                    ru, v = v, ru
                parent[v] = ru
                size[ru] += size[v]
                total += w
                taken += 1
        return total if taken == need else -1
    # Sparse graph: pack each edge into a single int (weight in the high
    # bits, then u, then v) so the sort runs on plain ints, which is
    # faster than sorting (weight, u, v) tuples.
    packed = [
        (w << 34) | (u << 17) | v
        for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3])
    ]
    packed.sort()
    for x in packed:
        w = x >> 34
        u = (x >> 17) & MASK17
        v = x & MASK17
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if ru != v:
            if size[ru] < size[v]:
                ru, v = v, ru
            parent[v] = ru
            size[ru] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    stem, data = read_graph()
    answer = mst_total(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, stem + ".out"), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
