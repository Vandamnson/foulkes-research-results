"""Enumerate the endpoint choices for both choices of the singleton arms."""
from collections import Counter
from itertools import product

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


def parts(n, top):
    yield ()
    for i in range(min(n,top),1,-1):
        for tail in parts(n-i,i):
            yield (i,)+tail


def check(high, l, extra, redirect):
    h = len(high)
    k = sum(high)+l
    a = k+extra
    e = sum(x-1 for x in high)
    arm = 3-int(redirect is not None)
    assert l >= h+arm
    target = list(high)+[1]*l+[0]*(e+extra)
    assert len(target) == a
    graph = []
    idx = h+l
    for j, c in enumerate(high):
        graph += [(j,j+h)]*2
        for _ in range(c-1-int(j == redirect)):
            graph.append((j,idx))
            idx += 1
    if redirect is not None:
        graph.append((a,redirect))
    free = list(range(2*h,h+l))
    T = [free.pop() for _ in range(arm)]
    graph.extend((a,i) for i in T[:-1])
    if len(free)%2:
        x = free.pop()
        graph += [(a,x),(x,T[-1])]
    else:
        graph.append((a,T[-1]))
    count = h+len(free)//2
    while free:
        graph += [(free.pop(),free.pop())]*2
    assert len(graph) == k, (k, high,l,extra,redirect,T,graph)
    winners = losses = 0
    for r, v, J, mult in outputs(graph,a+1):
        if sum(x >= 2 for x in v.values()) > h:
            losses += mult
            continue
        assert r == a and [v[i] for i in range(a)] == target
        assert J == set(T) | set(range(idx,a))
        assert len(J) == extra+3
        winners += mult
    assert winners == 2**count
    return winners, losses


if __name__ == "__main__":
    for k in (17,18,19):
        stats = Counter()
        for high in parts(k,k):
            l = k-sum(high)
            if l < len(high)+3:
                continue
            for extra, red in product((0,1,6), (None,)+tuple(range(len(high)))):
                win, loss = check(high,l,extra,red)
                stats["ordinary" if red is None else "redirected"] += 1
                stats["winning assignments"] += win
                stats["excluded assignments"] += loss
        print(k, dict(sorted(stats.items())))
