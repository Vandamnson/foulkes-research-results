"""Check the weight-preserving injection with mixed chains of partitions."""
from collections import defaultdict
from functools import cache
from itertools import combinations_with_replacement, product
assert __debug__


@cache
def shapes(rank, limit):
    return tuple(x[::-1] for x in combinations_with_replacement(range(limit+1), rank))


def edges(rank, steps):
    for t in range(len(steps)+1):
        for i in range(rank-1):
            yield t*rank+i, t*rank+i+1, 0
    for t, vertical in enumerate(steps):
        p = t*rank
        for i in range(rank):
            yield p+rank+i, p+i, 0
            if vertical:
                yield p+i, p+rank+i, -1
            elif i+1 < rank:
                yield p+i, p+rank+i+1, 0


def valid(m, constraints):
    return all(m[i] >= m[j]+b for i, j, b in constraints)


def chains(rank, steps, limit, first):
    partial = [(first,)+(0,)*(rank-1)]
    for step in steps:
        tests = list(edges(rank, (step,)))
        partial = [p+s for p in partial for s in shapes(rank, limit)
                   if valid(p[-rank:]+s, tests)]
    out = defaultdict(list)
    for p in partial:
        out[p[-rank:]].append(p)
    return out


def swap(a, b, constraints):
    t = [x+1 for x in b]
    group = {0}
    graph = [(i, j) for i, j, d in constraints if min(a[i], t[i]) < max(a[j], t[j])+d]
    while True:
        old = len(group)
        for i, j in graph:
            if i in group or j in group:
                group.update((i, j))
        if len(group) == old:
            break
    return (tuple(t[i] if i in group else x for i, x in enumerate(a)),
            tuple((a[i] if i in group else x)-1 for i, x in enumerate(t)))


def test(rank, length, limit):
    count = mixed = 0
    for steps in product((0, 1), repeat=length):
        constraints = list(edges(rank, steps))
        pools = [chains(rank, steps, limit, j) for j in range(limit+1)]
        for j in range(1, limit):
            for terminal, rows in pools[j+1].items():
                if terminal not in pools[j-1]:
                    continue
                mid = set(pools[j][terminal])
                seen = set()
                for a, b in product(rows, pools[j-1][terminal]):
                    c, d = swap(a, b, constraints)
                    assert c in mid and d in mid and (c, d) not in seen
                    assert tuple(x+y for x, y in zip(a, b)) == tuple(x+y for x, y in zip(c, d))
                    assert (a, b) == swap(c, d, constraints)
                    seen.add((c, d))
                    count += 1
                    mixed += 0 < sum(steps) < length
    print("rank steps limit", rank, length, limit, "pairs", count, "mixed", mixed, flush=True)


if __name__ == "__main__":
    test(2, 4, 3)
    test(3, 3, 3)
    test(4, 3, 3)
