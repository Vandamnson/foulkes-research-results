"""Count negative weights and stabilizer roots on tuples of orthonormal monomials."""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from functools import lru_cache


@lru_cache(None)
def mon(t, q):
    return tuple(combinations_with_replacement(range(t), q))


def full(rows, t):
    return set().union(*map(set, rows)) == set(range(t))


def symmetric(rows, i, j):
    # Both changes of variables must preserve the old monomial subspace.
    for a, b in ((i, j), (j, i)):
        for m in rows:
            if a in m:
                v = list(m)
                v.remove(a)
                v.append(b)
                if tuple(sorted(v)) not in rows:
                    return False
    return True


@lru_cache(None)
def neg_table(c, q, w):
    # Count the layer-zero and y-degree >=2 spaces, before subtracting
    # all infinitesimal changes moving y.
    s = 0
    for deg in [q+1, *range(q)]:
        s += sum(sum(c[l] for l in term) < w for term in mon(len(c), deg))
    return s


def test(rows, t, cs, stats):
    if not full(rows, t):
        return
    roots = [(i, j) for i, j in combinations(range(t), 2) if symmetric(rows, i, j)]
    for c in cs:
        if not any(c):
            continue
        w = [sum(c[x] for x in row) for row in rows]
        n = sum(c[i] != c[j] for i, j in roots)
        before = sum(neg_table(c, len(row), u) for row, u in zip(rows, w))
        # The discarded spaces x_i phi and derivative_i phi have weights
        # c_i and -c_i and are injective by full support.
        left = before-sum(x != 0 for x in c)
        assert left > n, (c, w, rows, n, left)
        stats["tests"] += 1
        stats["smallest surplus"] = min(stats["smallest surplus"], left-n)
        stats["nonzero root costs"] += int(n > 0)
        if min(c) > 0:
            for i, j in roots:
                if 0 < abs(c[i]-c[j]) <= min(c) and c[i]+c[j] >= max(w):
                    stats["pairs requiring last count"] += 1


if __name__ == "__main__":
    for t, q in [(2, 3), (2, 4), (3, 3)]:
        stats = Counter({"smallest surplus": 10**8})
        cs = list(product([-2, -1, 0, 1, 2, 4], repeat=t))
        for size in range(2, min(4, len(mon(t, q)))+1):
            for rows in combinations(mon(t, q), size):
                test(rows, t, cs, stats)
        print("t, q", t, q, sorted(stats.items()))
    stats = Counter({"smallest surplus": 10**8})
    for t in range(3, 7):
        for q in range(3, 7):
            rows = tuple((0,)*(q-1)+(i,) for i in range(1, t))
            test(rows, t, [(1,)+x for x in product((5, 6, 7), repeat=t-1)], stats)
    assert stats["pairs requiring last count"] > 0
    print("shared factor examples", sorted(stats.items()))
