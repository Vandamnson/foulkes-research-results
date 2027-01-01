"""Exact binary comparisons at the two smallest site counts for the cut at six.

A symmetric character is a tuple from highest weight to lowest in steps of two.
For ordinary polynomials in q the same storage is in ascending order.
"""
from collections import defaultdict
from functools import cache
from itertools import product
from math import comb, factorial, lcm


def times(*factors):
    a = (1,)
    for b in factors:
        if not b:
            return ()
        c = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    c[i+j] += x*y
        a = tuple(c)
    return a


def bracket(n):
    return (1,)*n


def character(*terms):
    d = max(len(f) for sign, f in terms)
    out = [0]*d
    for sign, f in terms:
        if not f:
            continue
        assert (d-len(f)) % 2 == 0
        for i, x in enumerate(f):
            out[(d-len(f))//2+i] += sign*x
    return tuple(out)


@cache
def G(h, p):
    if min(h, p) < 0:
        return ()
    a = [1]+[0]*(h*p)
    for j in range(1, h+1):
        for i in range(h*p, p+j-1, -1):
            a[i] -= a[i-p-j]
        for i in range(j, h*p+1):
            a[i] += a[i-j]
    assert sum(a) == comb(h+p, h) and a == a[::-1]
    return tuple(a)


def positive(f):
    return not f or (f == f[::-1] and f[0] >= 0 and
                     all(f[i] >= f[i-1] for i in range(1, (len(f)+1)//2)))


def W(s, g):
    if g == 3:
        return times(bracket(3), bracket(s-5))
    assert g == 4
    a = {6: (2, 3, 2), 7: (3, 7, 9, 6)}[s]
    return character(*[(v, bracket(2*s-6-2*i)) for i, v in enumerate(a)])


def families(s, i):
    # Each entry represents sign * C(z) * G(h,D+t) * product of [aD+b].
    # Index 0 is the separate case of x=0, with D=y.
    t = s-3
    if i == 0:
        for g in (3, 4):
            yield 1, times(W(s, g), G(s+1, s-g)), s, -1, ()
        yield -1, times(bracket(s-4), G(s, t)), s, 0, ()
        yield 1, bracket(s-4), s, t, ()
        if s == 6:
            yield 1, (1,), 0, 0, ((6, 16),)
        return
    for g in (3, 4):
        v = s+1-g
        yield 1, times(W(s, g), G(i, v-i)), s+1-i, v-2, ()
    for j in (i, i+1):
        if j <= t:
            yield -1, times(bracket(s-4), G(j, t-j)), s-j, t, ((1, 0),) if j == i else ()
    if s == 6 and i == 1:
        yield 1, (1,), 0, 0, ((1, 0), (5, 17))


def evaluate(terms, D):
    return character(*[(sign, times(c, G(h, D+t), *(bracket(a*D+b) for a, b in r)))
                       for sign, c, h, t, r in terms])


def normalized(terms):
    # Denominator prod_{h=2}^H (1-q^h) after weight subtraction.
    def top(term):
        sign, c, h, t, r = term
        return h+sum(a for a, _ in r), h*t+len(c)-1+sum(b-1 for _, b in r)
    H = max(top(v)[0] for v in terms)
    offset = max(top(v)[1] for v in terms)
    rows = [defaultdict(int) for i in range(H+1)]
    for term in terms:
        sign, c, h, t, r = term
        L, w = top(term)
        assert (H-L) % 2 == (offset-w) % 2 == 0
        numer = [(1, t+j) for j in range(1, h+1)]+list(r)
        factors = list(range(h+1, H+1))
        for _ in r:
            e = factors.pop()
            c = times(c, bracket(e))   # (1-q^e)/(1-q)
        for e in factors:
            c = times(c, (1,)+(0,)*(e-1)+(-1,))
        for subset in product((0, 1), repeat=len(numer)):
            row, pos = (H-L)//2, (offset-w)//2
            for take, (a, b) in zip(subset, numer):
                row += take*a
                pos += take*b
            assert pos >= 0
            f = sign*(-1)**sum(subset)
            for j, v in enumerate(c):
                rows[row][pos+j] += f*v
    return H, offset, [{j: v for j, v in r.items() if v} for r in rows]


def short_coeffs(row, H, n):
    a = [row.get(j, 0) for j in range(n)]
    for h in range(2, H+1):
        for j in range(h, n):
            a[j] += a[j-h]
    return a


def lower(row, H, base):
    # Return an integer polynomial lower bound for all u >= base,
    # scaled by d! * T^d. The period is T.
    T, d = lcm(*range(2, H+1)), H-2
    f = [row.get(j, 0) for j in range(1+max(row, default=0))]
    for h in range(2, H+1):
        f = times(f, tuple(int(j % h == 0) for j in range(T-h+1)))
    assert len(f)-1 < base+(d+1)*T
    residues = [[0]*(d+1) for _ in range(T)]
    for a, v in enumerate(f):
        if not v:
            continue
        coeff = times((v,), *((k*T-a, 1) for k in range(1, d+1)))
        for j, w in enumerate(coeff):
            residues[a % T][j] += w
    return [min(col) for col in zip(*residues)]


def poly_sum(polys, transforms):
    # Sum P_r(aX+bY+c) in ordinary monomials.
    out = defaultdict(int)
    for p, (a, b, c) in zip(polys, transforms, strict=True):
        assert min(a, b, c) >= 0
        for j, v in enumerate(p):
            for i in range(j+1):
                for k in range(j-i+1):
                    out[i, k] += (v * comb(j, i) * comb(j-i, k)
                                  * a**i * b**k * c**(j-i-k))
    return {k: v for k, v in out.items() if v < 0}


def verify(s, i, B):
    terms = list(families(s, i))
    H, c, rows = normalized(terms)
    T, d = lcm(*range(2, H+1)), H-2
    scale = factorial(d)*T**d
    assert B > c >= 0
    exact = [short_coeffs(row, H, B) for row in rows]
    polys = [lower(row, H, B) for row in rows]
    for D in range(1 if i == 0 else 3, B):
        A = evaluate(terms, D)
        assert positive(A), (s,i,D)
        if D in (3, B-1):
            n = H*D+c
            raw = [0]*(n+2)
            for r, row in enumerate(rows):
                for j, v in enumerate(short_coeffs(row, H, n+2-r*D)):
                    raw[j+r*D] += v
            a = (0,)*((n+1-len(A))//2)
            u = a+A+a
            assert raw == [x-y for x, y in zip(u+(0,), (0,)+u)]
    checked = 0
    for k in range(1+H//2):
        # l = kD + u. For small u, keep the last term exactly.
        for u in range(B if 2*k < H else c//2+1):
            d0 = max(B, 2*u-c) if 2*k == H-1 else B
            rem = poly_sum(polys[:k]+[[exact[k][u]*scale]],
                           [(k-r, 0, (k-r)*d0+u) for r in range(k+1)])
            assert not rem, (s, i, k, u, rem)
            checked += 1
        if 2*k == H:
            continue
        # u=B+X, D=u+1+Y or (last half strip) D=2u-c+Y.
        a, b = (2, -c) if 2*k == H-1 else (1, 1)
        rem = poly_sum(polys[:k+1], [(1+(k-r)*a, k-r, B+(k-r)*(a*B+b))
                                     for r in range(k+1)])
        assert not rem, (s, i, k, rem)
        checked += 1
    print(s, i, H, c, T, checked)


def delta(s, x, y, t):
    return character((1, times(G(s+x, y), G(s, x+t))),
                     (-1, times(G(s+y, x), G(s, y+t))))


def small(s):
    total = 0
    for D in range(3, 47):
        for x in range(1, (D+1)//2):
            y = D-x
            terms = [(-1, times(bracket(s-4), delta(s, x, y, s-3)))]
            if s == 6:
                terms.append((1, times(bracket(6), delta(s, x, y, 2))))
            for g in (3, 4):
                terms.append((1, times(W(s, g), delta(s+1, x-1, y-1, s+1-g))))
            assert positive(character(*terms)), (s, x, y)
            total += 1
    return total


if __name__ == '__main__':
    print('sites index slope offset period regions')
    for s in (6, 7):
        for i in range(s-2):
            verify(s, i, 64)
        print('direct comparisons at', s, 'sites:', small(s))
