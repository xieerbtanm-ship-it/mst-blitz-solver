# Minimum Spanning Tree Blitz Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/xieerbtanm-ship-it/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/xieerbtanm-ship-it/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum spanning tree solver in Python 3.13 (standard
library only), built for the [make.fun bounty "Minimum Spanning Tree
Blitz: Fastest Solver Wins"](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## What it does

For one graph it writes the exact total weight of a minimum spanning
tree, or `-1` when the graph is not connected. A graph of one vertex
is connected and answers `0`. All arithmetic is exact integer
arithmetic — weights go up to 2^62 and the answer can exceed 2^63, so
no floats are used anywhere.

## How it runs

The program is `main.py` at the repository root. For each test it reads
the case from `/input/<id>.in` (the only `.in` file in `/input`) and
writes the answer to `/output/<id>.out`. Standard input and output are
not used.

```sh
python3 main.py
```

For local testing, the directories can be overridden with environment
variables:

```sh
MST_INPUT_DIR=./examples/input MST_OUTPUT_DIR=./examples/out python3 main.py
```

## Method

- Kruskal's algorithm: sort the edges by weight, then take an edge
  whenever its endpoints lie in different components.
- Union-find with path halving and union by size, iterative find (no
  recursion, so long chains cannot hit Python's recursion limit).
- The solver stops as soon as `n - 1` edges are taken, instead of
  scanning the rest of the sorted list.
- Loops are dropped while parsing — they can never join two
  components — which keeps the sort smaller. Repeated edges are kept
  as-is; the lightest copy is simply taken first.
- Input is parsed in bulk from bytes through a lazy integer iterator,
  so no list of all integers is ever built.
- Output is a single line: the exact integer, or `-1`.

## Testing

Verified against all 7 public examples shipped with the bounty kit
(6 small cases plus the practice test of 17,600 vertices / 50,600
edges): every answer matches the reference output exactly. The
practice test runs in about 0.2 seconds wall time including Python
startup on the build machine, well inside its 1.5-second cap.
