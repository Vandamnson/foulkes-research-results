"""Exact finite-product checks for Theorem 1 and Corollary 2."""
from collections import Counter
from itertools import combinations, combinations_with_replacement


def multiply(edges, n):
    # Record y exponents. x exponents follow by subtracting these
    # from the column multidegree. Terms with equal y exponents combine.
    out = {(0,) * n: 1}
    for i, j in edges:
        nxt = Counter()
        for y, val in out.items():
            for pos, sign in ((j, 1), (i, -1)):
                v = list(y)
                v[pos] += 1
                if sum(v) - max(v) <= 1:
                    nxt[tuple(v)] += sign * val
        out = {y: a for y, a in nxt.items() if a}
    return out


def recover(edges, y, n):
    # Select the heavily used label. In a contributing monomial every
    # determinant except at most one already contains it.
    k = len(edges)
    c = max(range(n), key=y.__getitem__)
    bad = [e for e in edges if c not in e]
    assert len(bad) <= 1
    removed = {c}
    if bad:
        removed.add(bad[0][0])
    # Place c in each determinant. Keep every unaffected slot in place,
    # replacing each remaining slot of a removed label by a fresh singleton.
    occupied = []
    fresh = n
    for pair in edges:
        slot = pair.index(c) if c in pair else 0
        out = list(pair)
        out[slot] = c
        if out[1 - slot] in removed:
            out[1 - slot] = fresh
            fresh += 1
        assert all(pair[j] == out[j] for j in (0, 1) if pair[j] not in removed)
        occupied.append(tuple(out))
    count = Counter(j for e in edges for j in e)
    reset = Counter(j for e in occupied for j in e)
    assert all(count[i] == reset[i] for i in count if i not in removed)
    assert reset[c] == k and all(reset[i] == 1 for i in range(n, fresh))
    # y only at c gives a unique term with coefficient ±1, also after copying.
    for e in occupied:
        assert e.count(c) == 1
    return len(removed)


n = 5
pairs = list(combinations(range(n), 2))
for k in range(2, 8):
    tested = live = two = 0
    for edges in combinations_with_replacement(pairs, k):
        tested += 1
        poly = multiply(edges, n)
        if not poly:
            continue
        live += 1
        used = recover(edges, next(iter(poly)), n)
        two += int(used == 2)
        degrees = sorted(Counter(i for e in edges for i in e).values(), reverse=True)
        # All but at most one determinant use a common label, so after
        # deleting the two largest degrees the remaining mass is at most k.
        # Repeating t copies of one bracket with only its center shared
        # attains rho_t = 1/t. The ordinary end may have any degree.
        assert len(degrees) <= k + 2
        for t in range(1, k + 2):
            assert sum(x for x in degrees[2:] if x >= t) <= k
            assert t * (sum(x >= t for x in degrees) - 2) <= k
    print("order", k, "tested", tested, "survived", live, "two labels set aside", two)
