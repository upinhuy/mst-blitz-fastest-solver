# Minimum Spanning Tree Blitz — Fastest Solver

[![Competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/upinhuy/mst-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/upinhuy/mst-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree solver for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) — join make.fun with my referral link: https://make.fun/r/hv9zk8y5

## What it does

`main.py` reads one undirected weighted graph from `/input/<id>.in` and
writes the exact total weight of its minimum spanning tree to
`/output/<id>.out`, or `-1` when the graph is not connected. The first
line holds the vertex count `n` and edge count `m`; each of the next `m`
lines holds `u v w` (0-based endpoints, integer weight, `0 <= w < 2**62`).

## How it is fast

Kruskal's algorithm on exact Python integers, tuned for constant factor:

- **Packed-int sort** — each edge is packed into a single integer
  (`weight | u | v`, weight in the high bits) so the sort runs on plain
  ints instead of tuples.
- **Iterative union-find** — path halving with union by size, no
  recursion, so a 50,000-vertex chain never hits the recursion limit.
- **Lazy heap for dense graphs** — when `m > 8 * n`, the edges are
  heapified once and popped only until the tree is complete, instead of
  paying for a full sort.
- **Early exits** — a single vertex answers `0` at once; fewer than
  `n - 1` edges can never connect the graph, so the answer is `-1`
  without sorting.

Exactness is kept everywhere: weights are never floats, nothing is
truncated to 32 or 53 bits, and the total is a full Python integer, so
answers past 2**63 come out in full. Loops, repeated edges, weight-0
edges, isolated vertices and disconnected graphs are all handled.

## Run it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Python 3.13, standard library only, no network.

## License

MIT — see [LICENSE](LICENSE).
