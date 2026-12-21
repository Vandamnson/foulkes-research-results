"""Exact transport and moment checks on the branching graph, without floating point."""
from collections import Counter, deque
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement, product
from math import prod


def strip(top, low):
    return all(a >= c >= b for a, b, c in zip(top, top[1:]+(0,), low))


@cache
def children(a):
    return tuple(product(*(range(y, x+1) for x, y in zip(a, a[1:]))))


@cache
def dimension(a):
    return prod(F(a[i]-a[j]+j-i, j-i)
                for i in range(len(a)) for j in range(i+1, len(a))).numerator


@cache
def branch(a, m):
    if len(a) == m:
        return Counter({a: dimension(a)})
    out = Counter()
    for c in children(a):
        out.update(branch(c, m))
    assert sum(out.values()) == dimension(a)
    return out


def transport(a, b, m):
    aa, bb = branch(a, m), branch(b, m)
    total = dimension(a)*dimension(b)
    graph = {}
    source, sink = "s", "t"

    def edge(x, y, cap):
        graph.setdefault(x, {})[y] = cap
        graph.setdefault(y, {})[x] = 0

    for x, val in aa.items():
        edge(source, (0, x), val*dimension(b))
    for y, val in bb.items():
        edge((1, y), sink, val*dimension(a))
    for x, y in product(aa, bb):
        if strip(x, y) and sum(x)-sum(y) <= sum(a)-sum(b):
            edge((0, x), (1, y), total)
    flow = 0
    while flow < total:
        prev, queue = {source: None}, deque([source])
        while queue and sink not in prev:
            v = queue.popleft()
            for w, cap in graph[v].items():
                if cap and w not in prev:
                    prev[w] = v
                    queue.append(w)
        assert sink in prev, (a, b, m, flow, total)
        w, path = sink, []
        while w != source:
            path.append((prev[w], w))
            w = prev[w]
        amount = min(graph[x][y] for x, y in path)
        flow += amount
        for x, y in path:
            graph[x][y] -= amount
            graph[y][x] += amount
    assert flow == total


def variance(a):
    n = len(a)
    square = sum(x*x for x in a)-F(sum(a)**2, n)
    linear = sum((n-1-2*i)*x for i, x in enumerate(a))
    return (square+linear)/(n*n-1)


@cache
def moment(a, k, z):
    if k == len(a):
        return z**sum(a)*dimension(a)
    return sum(z**(sum(a)-sum(c))*moment(c, k-1, z)
               for c in children(a)) if k else F(dimension(a))


flows = mart = moments = 0
for n in range(2, 7):
    labels = [x[::-1] for x in combinations_with_replacement(range(5), n)]
    for a in labels:
        if n >= 3:
            lhs = sum(dimension(c)*variance(c) for c in children(a))
            assert lhs == dimension(a)*variance(a)
            mart += 1
        for z in [F(1, 3), F(5, 4), F(2)]:
            mean = moment(a, 1, z)/dimension(a)
            for k in range(2, n+1):
                assert moment(a, k, z) <= dimension(a)*mean**k
                moments += 1
        if n <= 5 and a[0] <= 3:
            for b in labels:
                if a != b and strip(a, b):
                    for m in range(1, n):
                        transport(a, b, m)
                        flows += 1
print("Horizontal strip transport problems solved:", flows)
print("Variance martingale identities:", mart)
print("Joint moment upper bounds including negative tilts:", moments)
