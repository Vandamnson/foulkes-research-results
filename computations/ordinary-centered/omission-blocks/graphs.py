"""Enumerate the endpoint choices for both isolations in the draft."""
from collections import Counter
from itertools import combinations_with_replacement, product

assert __debug__


def outputs(edges, n):
    # Memoize by the occupied set as more edges receive endpoints.
    deg = Counter(j for edge in edges for j in edge)
    V = set(range(n))
    for r in range(n):
        states = Counter({frozenset(): 1})
        for edge in edges:
            if r in edge:
                continue
            nxt = Counter()
            for occ, c in states.items():
                for i in edge:
                    if i not in occ:
                        nxt[occ | {i}] += c
            states = nxt
            if not states:
                break
        for occ, mult in states.items():
            v = {j: deg[j] - int(j in occ) for j in V - {r}}
            assert sum(v.values()) == len(edges)
            yield r, v, V - {r} - occ, mult


def twelve():
    cnt = 0
    for a in (12, 20):
        for attach in combinations_with_replacement(range(6), 3):
            edges = []
            for i in range(3):
                edges += [(i, i+3)]*2+[(a, i), (i+6, attach[i])]
            data = list(outputs(edges, a+1))
            assert len(data) == 1
            r, v, J, mult = data[0]
            assert r == a and J == set(range(9, a)) and mult == 8
            assert all(v[i] == int(i < 6)+int(i < 3)+attach.count(i) for i in range(a))
            cnt += 1
    print("twelve-edge graphs", cnt)


def star(high, l, extra):
    h = len(high)
    k = sum(high)+l
    e = sum(x-1 for x in high)
    a = k+extra
    assert l >= h+3
    target = list(high)+[1]*l+[0]*(e+extra)
    assert len(target) == a
    edges = []
    idx = h+l
    for j, c in enumerate(high):
        edges += [(j, j+h)]*2
        for _ in range(c-1):
            edges.append((j, idx))
            idx += 1
    free = list(range(2*h, h+l))
    T = [free.pop() for _ in range(3)]
    edges.extend((a, j) for j in T[:2])
    if len(free) % 2:
        x = free.pop()
        edges += [(a, x), (x, T[-1])]
    else:
        edges.append((a, T[-1]))
    m = h+len(free)//2
    while free:
        edges += [(free.pop(), free.pop())]*2
    assert len(edges) == k
    kept = removed = entries = 0
    for r, v, J, mult in outputs(edges, a+1):
        entries += 1
        if sum(x >= 2 for x in v.values()) > h:
            removed += mult
            continue
        assert r == a and [v[j] for j in range(a)] == target
        assert J == set(T) | set(range(idx, a))
        kept += mult
    assert kept == 2**m
    return entries, kept, removed


if __name__ == "__main__":
    twelve()
    count = entries = kept = removed = 0
    for high in ((), (2,), (3,), (5,), (7, 3), (3, 2), (2, 2, 2), (3, 2, 2, 2), (2,)*5):
        for l, z in product((len(high)+4, len(high)+5, 10, 11), (0, 1, 5)):
            a, b, c = star(high, l, z)
            count += 1
            entries += a
            kept += b
            removed += c
    print("star graphs", count, "states", entries, "kept", kept, "removed", removed)
