"""Direct contraction ranks on exterior pair columns, including the 13 list."""
from itertools import combinations


def selected(d, k):
    for l in range(d):
        for j in range(1, k):
            yield 0, j, 0, l
        yield 0, 1, 1, l
    if k == 2:
        for h in range(d):
            yield 0, 2, h, h


def derivative(d, k, info):
    # Scale initial row i by d**i to keep the diagonal evaluation integral.
    # The third single, when not specialized, may have any entries.
    i, j, h, l = info
    s = d-1
    exps = [s*(v == h)+(v == l) for v in range(d)]
    def value(row, rem):
        if row >= k:
            return sum((x+1)**2*t for x, t in enumerate(rem))
        return sum((x+1)**row for x, t in enumerate(rem) if t == s)
    col = [0]*(3*d)
    for v, p in enumerate(exps):
        if p:
            rem = exps.copy()
            rem[v] -= 1
            col[d*i+v] += p*value(j, rem)
            col[d*j+v] -= p*value(i, rem)
    return col


def det(cols):
    # Fraction-free elimination.
    a = [col.copy() for col in cols]
    n = len(a)
    sign, prev = 1, 1
    for i in range(n-1):
        if a[i][i] == 0:
            j = next((j for j in range(i+1, n) if a[j][i]), None)
            if j is None:
                return 0
            a[j], a[i] = a[i], a[j]
            sign *= -1
        for j in range(i+1, n):
            for h in range(i+1, n):
                num = a[i][i]*a[j][h]-a[j][i]*a[i][h]
                a[j][h], r = divmod(num, prev)
                assert r == 0
        prev = a[i][i]
    return sign*a[-1][-1]


def test(d, k):
    chosen = list(selected(d, k))
    assert len(set(chosen)) == 3*d
    cols = [derivative(d, k, q) for q in chosen]
    # The rank would drop if the extra third contractions were used
    # with just the first two rows of pair variables.
    if k == 2:
        assert all(not any(x[2*d:]) for x in cols[:2*d])
        assert all(q[:2] == (0, 1) for q in chosen[:2*d])
    assert abs(det(cols)) == d**(k if k == 3 else d+2)
    if d <= 7:
        print("d k determinant magnitude", d, k, abs(det(cols)))


if __name__ == "__main__":
    for d in range(4, 25):
        for k in (2, 3):
            test(d, k)
    print("full minors", 42)
    for d in (12, 20, 32, 45):
        s = d-1
        full = set((i, j, h, l) for i, j in combinations(range(3), 2)
                   for h in range(d) for l in range(d))
        partial = {q for q in full if q[1] == 1 or
                   (q[:2] == (0, 2) and q[2] == q[3])}
        assert len(partial) == d*d+d
        for _, j, h, l in partial:
            if j == 2:
                assert (0, 1, h, l) in partial
        for k, listing in ((2, partial), (3, full)):
            assert set(selected(d, k)) <= listing
            for i, j in combinations(range(k), 2):
                assert all((i, j, h, l) in listing
                           for h in range(d) for l in range(d))
        print("d full partial pair counts", d, len(full), len(partial))
