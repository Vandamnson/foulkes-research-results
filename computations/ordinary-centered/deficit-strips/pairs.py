"""Check both the exact singleton minimum of Lemma 5 and a second construction."""
from itertools import combinations
from collections import Counter
from fractions import Fraction
from functools import cache
assert __debug__


def partitions(n, m, d):
    if not d:
        if not n:
            yield ()
        return
    for i in range(min(n, m), -1, -1):
        if n-i <= (d-1)*i:
            for tail in partitions(n-i, i, d-1):
                yield (i,)+tail


@cache
def minimum(shape):
    # Stop at a single row. Each step uses vertical Pieri on a pair.
    out = [] if shape[1] else [shape[0]]
    for i, j in combinations(range(len(shape)), 2):
        if shape[j]:
            sub = tuple(v-int(r == i or r == j) for r, v in enumerate(shape))
            if sorted(sub, reverse=True) == list(sub):
                out.append(minimum(sub))
    return min(out)


def run(d, maximum):
    edges = list(combinations(range(d), 2))
    earlier = [(x, y) for x in edges for y in edges if x != y and
               x[0] <= y[0] and x[1] <= y[1]]
    def degree(a):
        return [sum(v for e, v in a.items() if i in e) for i in range(d)]
    def levels(a):
        return [degree({e: 1 for e in edges if a[e] >= t})
                for t in range(1, 1+max(a.values()))]
    def check(a):
        assert all(a[x] >= a[y] >= 0 for x, y in earlier)
        for level in levels(a):
            assert sorted(level, reverse=True) == level

    stats = Counter()
    for size in range(1, maximum+1):
        for rho in partitions(size, size, d):
            excess = 2*rho[0]-size
            stats["partitions"] += 1
            budget = minimum(rho)
            assert budget == max(excess, size % 2)
            stats["singleton sum"] += budget
            if excess >= 0:
                a = {e: rho[e[1]] if e[0] == 0 else 0 for e in edges}
                stats["dominant"] += 1
            else:
                # The convex minimization for loopless complete graphs has
                # the form x_ij=max(0,p_i+p_j). Solve its active equations
                # exactly on ordered supports and verify the dual signs.
                a = minimize(rho, edges)
                assert degree(a) == list(rho)
                assert all(a[x] >= a[y] >= 0 for x, y in earlier)
                a = {e: int(v) for e, v in a.items()}
                steps = 0
                while True:
                    residual = [x-y for x, y in zip(rho, degree(a))]
                    bad = next((i for i in range(d-1) if residual[i] < residual[i+1]), None)
                    if bad is None:
                        break
                    level = next(t for t, deg in enumerate(levels(a), 1)
                                 if deg[bad] > deg[bad+1])
                    a = {e: v-int(v >= level) for e, v in a.items()}
                    steps += 1
                    assert steps <= d*d
                stats["repaired"] += steps > 0
                stats["most levels removed"] = max(stats["most levels removed"], steps)
            check(a)
            single = [x-y for x, y in zip(rho, degree(a))]
            assert sorted(single, reverse=True) == single and min(single) >= 0
            assert sum(single) <= max(excess, 0)+d*d*(1+d*d)
            assert sum(single) >= budget
            stats["rounding extra"] = max(stats["rounding extra"], sum(single)-budget)
    print("letters", d, "through size", maximum, dict(stats), flush=True)

@cache
def inverses(m):
    # Each row i has its neighbors to the right up to a last index.
    # The successive last indices weakly decrease. All positive vertices
    # touch vertex 0. Strict balance permits a triangle on 0,1,2.
    def supports(i, last, active):
        if last <= i:
            yield active
            return
        for top in range(last, i-1, -1):
            if i == 1 and top < 2:
                continue
            yield from supports(i+1, top, active+[(i, j) for j in range(i+1, top+1)])

    out = []
    for active in supports(1, m-1, [(0, j) for j in range(1, m)]):
        rows = [[Fraction(sum(i in e and j in e for e in active)) for j in range(m)]
                +[Fraction(i == j) for j in range(m)] for i in range(m)]
        for i in range(m):
            rows[i] = [v/rows[i][i] for v in rows[i]]
            for j in range(m):
                if j != i:
                    rows[j] = [x-rows[j][i]*y for x, y in zip(rows[j], rows[i])]
        out.append((active, [row[m:] for row in rows]))
    return out


def minimize(rho, edges):
    m = sum(x > 0 for x in rho)
    for support, inverse in inverses(m):
        p = [sum(x*y for x, y in zip(row, rho)) for row in inverse]
        if all((p[i]+p[j] >= 0 if (i, j) in support else p[i]+p[j] <= 0)
               for i, j in edges if j < m):
            return {(i, j): (p[i]+p[j] if (i, j) in support else 0) for i, j in edges}
    raise AssertionError(rho)


if __name__ == "__main__":
    for d, total in [(2, 80), (4, 46), (6, 26)]:
        run(d, total)
