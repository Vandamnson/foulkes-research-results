"""Certificate for r=3, p=0,1 using four or six specified sites.
All interpolation and gcd calculations here use integers.
"""
from math import factorial as fac, gcd, perm, comb
from random import Random
from direct import compact, det, null

assert __debug__


def partitions(n):
    if n == 0:
        yield ()
    else:
        for f in partitions(n-1):
            yield f+(((n-1,), (), 1),)
            for j, (x, _, e) in enumerate(f):
                yield f[:j]+((x+(n-1,), (), e+1),)+f[j+1:]


def columns(l, p):
    if p == 0:
        yield from partitions(l)
    else:
        assert p == 1
        for f in partitions(l+1):
            for j, (x, _, k) in enumerate(f):
                if k >= 2:
                    yield f[:j]+((x, (0,), k-1),)+f[j+1:]


def probes(rng, n, l, p):
    if p:
        bs = [rng.randint(-3, 3) for _ in range(n-2)]+[0, 1]
        xs = [[rng.randint(-3, 3) for _ in range(l+p)] for _ in range(n-2)]
        last = [-sum(b*x[i] for b, x in zip(bs, xs)) for i in range(l+p)]
        xs += [[-v-sum(x[i] for x in xs) for i, v in enumerate(last)], last]
        assert all(sum(b*x[i] for b, x in zip(bs, xs)) == sum(x[i] for x in xs) == 0
                   for i in range(l+p))
        return [(x, [b], rng.randint(-3, 3)) for x, b in zip(xs, bs)], rng.randint(-4, 4)
    xs = [[rng.randint(-4, 4) for _ in range(l)] for _ in range(n-1)]
    xs.append([-sum(x[i] for x in xs) for i in range(l)])
    return [(x, [], rng.randint(-5, 5)) for x in xs], rng.randint(-4, 4)


def row_data(rows, shift, t, cols, p):
    n = len(rows)
    data = []
    extra = rows+[null(rows)]
    denominator = fac(n+2)
    for col in cols:
        terms = {}
        for i, (_, _, h) in enumerate(extra):
            poly = compact(extra, shift, i, t, col)
            for (mask, order, loss), v in poly.items():
                j = mask.bit_count()
                assert j <= n and loss <= 3+p
                if order and loss <= 2+j:
                    key = (i == n, order, loss)
                    coeff = 2*(-1)**j*(denominator//fac(2+j-loss))
                    if order == 2:
                        coeff *= -(h+shift)
                    terms[key] = terms.get(key, 0)+v*coeff
        data.append(terms)
    return data


def value(terms, a, n, p):
    # Scale by (n+2)! (a)_(3+p) (a-2). Taylor coefficient 2 already
    # contributes the factor 2 needed for the second derivative.
    return sum(v*perm(a-loss, 3+p-loss)*(a-3+order)*
               (a-1-n if dummy else 1)
               for (dummy, order, loss), v in terms.items())


def primitive(p):
    while p and not p[-1]:
        p.pop()
    if not p:
        return []
    d = gcd(*p)*(1 if p[-1] > 0 else -1)
    return [c//d for c in p]


def reconstruct(values, start):
    # Multiply by degree! before changing the binomial basis.
    d = len(values)-1
    out = [0]*(d+1)
    basis = [1]
    for j in range(d+1):
        factor = values[0]*(fac(d)//fac(j))
        for i, b in enumerate(basis):
            out[i] += factor*b
        values = [v-u for u, v in zip(values, values[1:])]
        basis = [u-(start+j)*v for u, v in zip([0]+basis, basis+[0])]
    return primitive(out)


def common(p, q):
    while q:
        while p and len(p) >= len(q):
            new = [q[-1]*v for v in p]
            for j, v in enumerate(q):
                new[len(p)-len(q)+j] -= p[-1]*v
            p = primitive(new)
        p, q = q, p
    return p


def evaluate(p, a):
    return sum(v*a**i for i, v in enumerate(p))


def check(t, p):
    n = 4+2*p
    cols = list(columns(3-t, p))
    if not cols:
        return
    rng = Random(4027+t)
    assert len(cols) == len(set(cols)) == ([5, 2, 1, 1], [17, 4, 1, 0])[p][t]
    div = []
    for trial in range(4):
        matrix = [row_data(*probes(rng, n, 3-t, p), t, cols, p) for _ in cols]
        def minor(a):
            return det([[value(terms, a, n, p) for terms in row] for row in matrix])
        degree = (5+p)*len(cols)
        vals = [minor(a) for a in range(n+1, n+degree+2)]
        poly = reconstruct(vals, n+1)
        assert poly
        assert minor(139)*evaluate(poly, 137) == minor(137)*evaluate(poly, 139)
        assert evaluate(poly, 139) != 0
        div = common(div, poly)
    print('p', p, 't', t, 'columns', len(cols), 'primitive gcd low to high', div)
    shifted = [sum(v*comb(i, j)*(n+1)**(i-j) for i, v in enumerate(div) if i >= j)
               for j in range(len(div))]
    print('minimum coefficient after shifting by', n+1, 'is', min(shifted))
    assert shifted and min(shifted) > 0


if __name__ == '__main__':
    for p in [0, 1]:
        for t in range(4):
            check(t, p)
