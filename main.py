#!/usr/bin/env python3
"""Fast exact minimum spanning tree solver (Kruskal).

Reads one case from /input/<id>.in (the only .in file in /input) and
writes the exact total weight of a minimum spanning tree to
/output/<id>.out, or -1 when the graph is not connected. A graph of
one vertex is connected and answers 0.

Input:  n m, then m lines "u v w" (undirected edge between 0-based
vertices u and v of weight w, 0 <= w < 2^62). Loops and repeated edges
may occur; loops never belong in a spanning tree.

All arithmetic is exact integer arithmetic (no floats anywhere): the
answer can exceed 2^63.

Method: Kruskal — sort edges by weight, then take an edge whenever its
ends lie in different components (union-find with path halving and
union by size, iterative find, no recursion). Stops as soon as n - 1
edges are taken.

Speed notes: the input is split and converted to integers lazily
through one iterator, so no 300k-element list of ints is ever built;
loops are dropped while parsing, keeping the sort smaller; the
union-find loop keeps its arrays in locals and exits early once the
tree is complete.

For local testing the input/output directories can be overridden with
the MST_INPUT_DIR / MST_OUTPUT_DIR environment variables.
"""

import os


def main():
    in_dir = os.environ.get("MST_INPUT_DIR", "/input")
    out_dir = os.environ.get("MST_OUTPUT_DIR", "/output")

    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        return
    case_id = in_name[:-3]

    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()

    # Lazy integer stream: map(int, ...) over the split bytes, consumed
    # one triple at a time — no intermediate list of all integers.
    it = map(int, data.split())
    try:
        n = next(it)
        m = next(it)
    except StopIteration:
        return

    # Build the edge list as (weight, u, v) triples so a plain sort
    # orders by weight. Loops are dropped here: they can never join
    # two components, and dropping them early keeps the sort smaller.
    edges = []
    append = edges.append
    for _ in range(m):
        try:
            u = next(it)
            v = next(it)
            w = next(it)
        except StopIteration:
            break
        if u != v:
            append((w, u, v))
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    par = parent
    sz = size

    total = 0
    taken = 0
    need = n - 1

    for w, u, v in edges:
        # Find root of u, with path halving.
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        ru = u
        # Find root of v, with path halving.
        while par[v] != v:
            par[v] = par[par[v]]
            v = par[v]
        if ru != v:
            # Union by size.
            if sz[ru] < sz[v]:
                ru, v = v, ru
            par[v] = ru
            sz[ru] += sz[v]
            total += w
            taken += 1
            if taken == need:
                break

    answer = total if taken == need else -1

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
