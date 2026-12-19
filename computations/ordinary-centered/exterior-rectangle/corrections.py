"""Linear equations in Lemma 3 over the rationals at explicit planes."""
from fractions import Fraction
from itertools import combinations_with_replacement, combinations
from math import comb


def reduced(columns, rows):
    # Gauss-Jordan reduction keeping every operation on the full matrix.
    A = [[Fraction(col[i]) for col in columns] for i in range(rows)]
    pivots = []
    for j in range(len(columns)):
        i = len(pivots)
        r = next((t for t in range(i, rows) if A[t][j]), None)
        if r is None:
            continue
        pivots.append(j)
        A[i], A[r] = A[r], A[i]
        divisor = A[i][j]
        A[i] = [x/divisor for x in A[i]]
        for s in range(rows):
            if s != i and A[s][j]:
                scalar = A[s][j]
                A[s] = [x-scalar*y for x, y in zip(A[s], A[i])]
        if len(pivots) == rows:
            break
    assert len(pivots) == rows
    return A, pivots


def columns(p, points, pairs):
    for i, j in pairs:
        for z in combinations_with_replacement(range(p), p+1):
            row = [0]*(p*len(points))
            for x in set(z):
                h = list(z)
                h.remove(x)
                h = tuple(h)
                row[j*p+x] = z.count(x)*points[i].get(h, 0)
                row[i*p+x] = -z.count(x)*points[j].get(h, 0)
            yield row


def combine(cols, lin, n):
    out = [0]*n
    for j, x in lin.items():
        out = [v+x*y for v, y in zip(out, cols[j])]
    return out


def test(p, k):
    base = list(combinations_with_replacement(range(p), p))
    points = [{(i,)*p: 1} for i in range(min(k, p))]
    points += [{h: 1} for h in base if h[0] != h[-1]][:k-len(points)]
    assert len(points) == k
    points.append({h: (i % 7)-3 for i, h in enumerate(base)})
    old = list(columns(p, points, combinations(range(k), 2)))
    mixed = list(columns(p, points, ((i, k) for i in range(k))))
    rows = p*k
    main, pivots = reduced(old, rows)
    extra, piv = reduced([v[rows:] for v in mixed], p)
    n = rows+p
    fixed = corrections = 0
    for j in range(len(old)):
        if j not in pivots:
            lin = {j: 1}
            lin.update({x: -main[i][j] for i, x in enumerate(pivots) if main[i][j]})
            assert not any(combine(old, lin, n))
            fixed += 1
    for j in range(len(mixed)):
        if j not in piv:
            lin = {j: 1}
            lin.update({x: -extra[i][j] for i, x in enumerate(piv) if extra[i][j]})
            vec = combine(mixed, lin, n)
            assert not any(vec[rows:])
            # Solve on the original pivot block by reducing the augmented column.
            if any(vec):
                corrections += 1
                inverse, _ = reduced([old[x] for x in pivots]+[vec], rows)
                correction = {x: -inverse[i][-1] for i, x in enumerate(pivots)}
                result = combine(old, correction, n)
                assert all(a+b == 0 for a, b in zip(vec, result))
    B = comb(2*p, p+1)
    assert fixed == comb(k, 2)*B-rows
    assert len(mixed)-len(piv) == k*B-p
    assert corrections
    print("p", p, "k", k, "first-row solutions", fixed, "later-row solutions",
          k*B-p, "nonzero corrections", corrections, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Turn on assertions")
    for p, k in ((3, 2), (3, 3), (4, 2), (4, 4), (4, 6)):
        test(p, k)
