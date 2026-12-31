"""Two independent ordinary calculations and a direct exterior calculation."""
from collections import Counter
from functools import lru_cache
from heapq import heappop, heappush
from itertools import combinations
from math import comb
from minimum import vectors, dot, signed, ordinary


def plus(x, y):
    return tuple(i+j for i, j in zip(x, y))


def mons(p, degree):
    # Generate all monomials up to the degree cap in increasing cost order.
    heap = [(0, (0,)*len(p), 0)]
    while heap:
        price, exps, start = heappop(heap)
        yield price, exps
        if sum(exps) < degree:
            for j in range(start, len(p)):
                shift = exps[:j] + (exps[j]+1,) + exps[j+1:]
                heappush(heap, (price + p[j], shift, j))


def wedge(p, degree, count, budget):
    # Select distinct monomials. Drop partial choices only if there are
    # too few monomials left or their cheapest completion exceeds budget.
    slots = []
    prefix = [0]
    for cost, key in mons(p, degree):
        if len(slots) >= count-1 and cost + prefix[count-1] > budget:
            break
        slots.append((cost, key))
        prefix.append(prefix[-1]+cost)
    if len(slots) < count:
        return {}
    dp = Counter({(count, 0, (0,)*len(p)): 1})
    for k, (cost, key) in enumerate(slots, 1):
        nxt = Counter()
        for (needed, used, exps), ways in dp.items():
            if k+needed <= len(slots) and used + prefix[k+needed]-prefix[k] <= budget:
                nxt[needed, used, exps] += ways
            if needed and used + cost + prefix[k+needed-1]-prefix[k] <= budget:
                nxt[needed-1, used+cost, plus(exps, key)] += ways
        dp = nxt
    return {(used, exps): ways for (need, used, exps), ways in dp.items() if not need}


@lru_cache(None)
def symmetric(p, degree, count, budget):
    slots = []
    for cost, exps in mons(p, degree):
        if cost > budget:
            break
        if cost:
            slots.append((cost, exps))
    ans = Counter()

    def walk(left, start, used, row):
        ans[used, row] += 1
        if left:
            for j in range(start, len(slots)):
                cost, key = slots[j]
                if cost + used > budget:
                    break
                walk(left-1, j, used+cost, plus(row, key))
    walk(count, 0, 0, (0,)*len(p))
    return ans


def raw(m, c, L, p, budget):
    # Evaluate every term in the first-column formula, regardless of
    # whether its source or target term is expected to cancel.
    ans = Counter()
    for i in range(m-L+1):
        marked = wedge(p, c-1, L+i, budget)
        for (d, alpha), ways in marked.items():
            for (u, beta), k in symmetric(p, c, m-L-i, budget-d).items():
                for v, gamma in mons(p, i):
                    if d+u+v > budget:
                        break
                    ans[plus(plus(alpha, beta), gamma)] += (-1)**i * ways*k
    return ans


def extract(raw_char, row, long_first):
    value = 0
    n = len(row) + int(long_first)
    for perm, sign in signed(n):
        shifts = [perm[i]-i for i in range(int(long_first), n)]
        value += sign * raw_char[plus(row, shifts)]
    assert value >= 0
    return value


def exterior(n, k, j):
    raw_char = Counter()
    for chosen in combinations(vectors(n, k), j):
        val = (0,)*n
        for row in chosen:
            val = plus(val, row)
        raw_char[val] += 1
    return raw_char


def test(n, k, j, P, N, gap, compare_direct, records):
    M = 2*comb(n+k, n+1)
    E = 2*comb(n+k, n+2)
    V = 2*E + M//2
    p = (2,) + (4,)*n + (4*k-1,)*P
    L = M+j+P
    a = L+N
    b = a+gap
    limit = 2*(V+N+1) + 4*(n*E+k*j) + (4*k-1)*P
    source = raw(a, b, L, p, limit)
    target = raw(b, a, L, p, limit)
    small = exterior(n, k, j)
    stats = Counter()
    for kap in vectors(n, k*j, k*j):
        if kap[0] > comb(n+k-1, n):
            continue
        e = extract(small, kap, False)
        stats['exterior positive' if e else 'exterior zero'] += 1
        for t in range(N+2):
            beta = (V+t,) + tuple(E+q for q in kap) + (1,)*P
            tail = tuple(i+1 for i in beta) + (1,)*(L-1-len(beta))
            assert b*a-sum(tail) >= tail[0] and dot(p, beta) <= limit
            S = extract(source, beta, True)
            T = extract(target, beta, True)
            # Test independence in the two asserted directions.
            for key in [(n, k, j, kap, P, N, t)] + ([(n, k, j, kap, P, None, t)] if t <= N else []):
                if key in records:
                    assert records[key] == (S, T)
                    stats['persistence comparisons'] += 1
                else:
                    records[key] = (S, T)
            if t == 0:
                assert S == T == e
            if t <= N:
                assert S == T
            else:
                assert T-S == e
            stats['padded coefficient pairs'] += 1
            if compare_direct:
                assert S == ordinary(a, b, tail)
                assert T == ordinary(b, a, tail)
                stats['full ordinary alternant pairs'] += 1
    return stats


def run():
    stats = Counter()
    records = {}
    for n, k, top in [(1, 2, 1), (2, 2, 3), (2, 3, 2), (3, 2, 2)]:
        for j in range(top+1):
            pads = [(0, 0), (1, 0), (0, 2), (1, 1)]
            if n == 1 and j == 0:
                pads.append((0, 3))  # Enough room for a higher marked count.
            for P, N in pads:
                for g in [1, 3]:
                    stats.update(test(n, k, j, P, N, g, n == 1 and g == 1 and j+P <= 1, records))
        print('Completed n, k =', n, k, flush=True)
    for N, expected in [(0, [(1, 1), (1, 2)]), (2, [(1, 1), (2, 2), (5, 5), (10, 11)])]:
        pairs = [records[1, 2, 0, (0,), 0, N, t] for t in range(N+2)]
        assert pairs == expected
        print('Example N =', N, pairs)
    print(dict(sorted(stats.items())))


if __name__ == '__main__':
    run()
