"""First coefficients of (12) from actual cofactors, on small integral frames."""
from math import factorial, prod
from random import Random
from direct import det

assert __debug__


def parts(r, top):
    if r == 0:
        yield ()
    for j in range(1, 1+min(r, top)):
        for v in parts(r-j, j):
            yield (j,)+v


def frame(rng, a):
    m = a-2
    w = [[1]+[int(i == j) for j in range(1, m)] for i in range(m)]
    v = [[rng.randint(-2, 2)]+x for x in w]
    y = [rng.randint(-2, 2) for _ in range(m)]
    t = [det(w[:j]+[y]+w[j+1:]) for j in range(m)]
    return v, y, t


def expected(points, part):
    return prod(sum(x**k for x in points) for k in part)


def expanded(columns, r, K, coeffs):
    n = len(columns)
    q = []
    for i in range(n):
        v = columns[i]
        p = (-1)**i*det(columns[:i]+columns[i+1:])
        q.append((p*v[0], p*v[1]))
    result = [0]*len(coeffs)
    for i, (x, y) in enumerate(q):
        if not x:
            continue
        for j, (b, _) in enumerate(q):
            if i == j or not b:
                continue
            vals = [x*w-y*v for s, (v, w) in enumerate(q) if s not in (i, j)]
            ps = [sum(z**k for z in vals) for k in range(1, r+1)]
            for h, part in enumerate(coeffs):
                result[h] += x**(K-r)*b**K*prod(ps[k-1] for k in part)
    return result


if __name__ == '__main__':
    for a, r in [(11, 3), (17, 5)]:
        K = (a-r)//2
        assert K > r
        rng = Random(921+r)
        cols = list(parts(r, r))
        rows = []
        # Use .5 times an even direction so every entry stays integral.
        for _ in cols:
            v, y, t = frame(rng, a)
            evaluated = []
            for s in range(2*a+1):
                evaluated.append(expanded([[1]+[s*k for k in y], [1]+[-s*k for k in y]]+v,
                                          r, K, cols))
            # Newton interpolation of coefficients 0 through r, scaled by (2a)!.
            low = [[0]*len(cols) for k in range(r+1)]
            basis = [1]+[0]*r
            scale = factorial(2*a)
            for j in range(2*a+1):
                for k in range(r+1):
                    for l, z in enumerate(evaluated[0]):
                        low[k][l] += z*basis[k]*(scale//factorial(j))
                evaluated = [[b-a0 for a0, b in zip(u, w)]
                             for u, w in zip(evaluated, evaluated[1:])]
                basis = [u-j*w for u, w in zip([0]+basis, basis)]
            assert not any(any(line) for line in low[:-1])
            row = [expected(t, part) for part in cols]
            # In this order of columns the common sign of the minor derivative is negative.
            assert low[-1] == [scale*2*(-1)**K*(-2)**r*v for v in row], (low[-1], row)
            rows.append(row)
        value = det(rows)
        assert value
        print('a', a, 'r', r, 'rank', len(cols), 'determinant', value)
