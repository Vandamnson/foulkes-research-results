"""Construct the anchor payments on balanced, sparse and uneven profiles."""
from collections import Counter
from random import Random
from math import isqrt

rand = Random(35713)


def next_order(n):
    return next(x-1 for x in range(n+1, 2*n+1)
                if all(x % t for t in range(2, isqrt(x)+1)))


def allocate(d, Q, M, B):
    K, r = sum(d), len(d)
    assert K >= 16*M+16 and (K-B) % M == 0 and d[0] <= d[1]+1
    payment = [0]*r
    if r >= 2*M:
        kind = "ordinary"
        t = r//(2*M)*(2*M)
        groups = [list(range(i, t, 2)) for i in (0, 1)]
        for j in range(t):
            payment[j] = 1
    elif d[1] < 4*M+4:
        kind = "paired"
        i = 2
        while sum(d[1:i:2]) < 2*M:
            i += 2
            assert i <= r
        groups = [list(range(i)), list(range(i, r-r%2))]
        for group in groups:
            pairs = group[::2]
            assert len(pairs) < M and sum(d[j+1] for j in pairs) >= 2*M
            remaining = M-len(pairs)
            for j in pairs:
                extra = min(remaining, d[j+1]-1)
                payment[j] = payment[j+1] = 1+extra
                remaining -= extra
            assert remaining == 0
    else:
        kind = "two"
        groups = [[0, 1]]
        payment[0] = payment[1] = M
        assert M+r-2 > r
    B1 = sum(payment)
    residual = [x-y for x, y in zip(d, payment)]
    assert min(residual) >= 0
    anchors = [j for group in groups for j in group]
    others = sum(1 for x in payment if x == 0)
    assert others < 2*M and len(anchors)+others == r
    assert B1 % M == 0 and B1 <= 4*M
    L = K-B1-B
    assert L % M == 0 and L > 2*M

    def pay(pool, count):
        for j in pool:
            n = min(residual[j], count)
            residual[j] -= n
            count -= n
        assert count == 0

    reserved = 0
    if len(groups) == 2:
        for group in groups:
            pay(group, Q+2)
            reserved += Q+2
    pay(anchors, B-reserved)
    blocks = (others+M-1)//M
    pay(anchors, blocks*M)
    assert sum(residual) == L-blocks*M
    return kind


counts = Counter()
for g in range(3, 61):
    M = next_order(g+1)
    Q = 6 if g == 3 else M
    B = 3*Q+g+1
    H = 2*M*((B+2*M-1)//(2*M))
    S = next_order(2*B-2)+4*M+g+2
    K = B+M*((max(S, 16*M+16)-B+M-1)//M)
    for r in range(2, H):
        for mode in range(6):
            if mode == 0:
                d = [K//r+int(j < K%r) for j in range(r)]
            elif mode == 1:
                d = [K-r+1]+[1]*(r-1)
            else:
                cuts = [0]+sorted(rand.sample(range(1, K), r-1))+[K]
                d = sorted((y-x for x, y in zip(cuts, cuts[1:])), reverse=True)
            top = d[0]+d[1]
            d[0:2] = [(top+1)//2, top//2]
            assert sum(d) == K and d[-1] >= 1 and d == sorted(d, reverse=True)
            counts[allocate(d, Q, M, B)] += 1
assert len(counts) == 3
print("3 <= g <= 60, profiles", sum(counts.values()), "allocations", sorted(counts.items()))
