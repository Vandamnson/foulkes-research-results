"""Exact tests of (1), (4), (6), and the bound (7) in Sum.md.

No third-party modules. Character arithmetic is over the integers.
"""
from collections import Counter
from functools import cache
from itertools import product
from math import factorial, prod


def partitions(d, height, top=None):
    if not d:
        yield ()
    elif height:
        for x in range(min(d, top or d), 0, -1):
            for rest in partitions(d-x, height-1, x):
                yield (x,)+rest


def normal(v):
    return tuple(sorted((x for x in v if x), reverse=True))


@cache
def subtraction(w):
    """Choices of a nonzero row vector alpha with j alpha <= w."""
    out = Counter()
    for j in range(1, max(w, default=0)+1):
        for alpha in product(*(range(x//j+1) for x in w)):
            n = sum(alpha)
            if n:
                out[n, j, normal(x-j*y for x, y in zip(w, alpha))] += 1
    return tuple((*key, c) for key, c in out.items())


@cache
def orbits(w, lo, hi):
    # Coefficients by number of rows in a multiset of nonzero monomials.
    # Take the logarithmic derivative in the variable counting rows.
    if not w:
        return (1,)
    if hi > sum(w):
        return orbits(w, lo, sum(w))
    out = [0]*(sum(w)//lo+1)
    for n, j, rest, count in subtraction(w):
        if lo <= n <= hi:
            for i, v in enumerate(orbits(rest, lo, hi)):
                out[i+j] += count*v
    for i in range(1, len(out)):
        assert out[i] % i == 0
        out[i] //= i
    return tuple(out)


@cache
def interlace(shape):
    if not shape:
        return ((),)
    return tuple(tuple(x for x in row if x)
                 for row in product(*(range(y, x+1)
                                      for x, y in zip(shape, shape[1:]+(0,)))))


@cache
def kostka(shape, wt):
    if not wt:
        return int(not shape)
    if shape < wt or len(shape) > len(wt):
        return 0
    if shape == wt:
        return 1
    return sum(kostka(u, wt[:-1]) for u in interlace(shape)
               if sum(u) == sum(wt)-wt[-1])


def decompose(parts, coeff):
    # parts are ordered in decreasing lexicographic order.
    out = {}
    for w in parts:
        x = coeff(w)-sum(v*kostka(shape, w) for shape, v in out.items() if v)
        assert x >= 0, (w, x)
        out[w] = x
    return out


def plethysm(n, m, shapes):
    """Uncentered orbits, followed by branching from the extra letter."""
    ans = {}
    for parts in shapes:
        branch = decompose(parts, lambda w: sum(orbits(w, 1, m)[:n+1]))
        for rho in parts:
            # The leading row dominates every rho_1 in these tests.
            assert n*m >= 2*sum(rho)
            v = branch[rho]-sum(ans[t] for t in interlace(rho) if t != rho)
            assert v >= 0
            ans[rho] = v
    return ans


def determinant(matrix):
    a = [row[:] for row in matrix]
    last = sign = 1
    for i in range(len(a)):
        k = next((j for j in range(i, len(a)) if a[j][i]), None)
        if k is None:
            return 0
        if k != i:
            sign = -sign
            a[k], a[i] = a[i], a[k]
        for r in range(i+1, len(a)):
            for s in range(i+1, len(a)):
                v, rem = divmod(a[r][s]*a[i][i]-a[r][i]*a[i][s], last)
                assert not rem
                a[r][s] = v
        last = a[i][i]
    return sign*last


@cache
def cycles(n, size):
    # Character of symmetric powers of the (n-1)-dimensional standard
    # representation at a permutation with cycle lengths given by pi.
    out = []
    for pi in partitions(n, n):
        h = [1]+[0]*size
        for k in pi:
            for j in range(k, size+1):
                h[j] += h[j-k]
        for j in range(size, 0, -1):
            h[j] -= h[j-1]
        z = prod(k**u*factorial(u) for k, u in Counter(pi).items())
        out.append((factorial(n)//z, h))
    return out


@cache
def centered(n, rho):
    # Schur functor of the standard representation, averaged over S_n.
    if len(rho) >= n:
        return 0
    if not rho:
        return 1
    r = len(rho)
    total = 0
    for mult, h in cycles(n, sum(rho)):
        m = [[h[x-i+j] if x-i+j >= 0 else 0 for j in range(r)]
             for i, x in enumerate(rho)]
        total += mult*determinant(m)
    val, rem = divmod(total, factorial(n))
    assert val >= 0 and rem == 0
    return val


def site_kernel(n, parts):
    free = decompose(parts, lambda w: sum(orbits(w, 2, n)))
    return {rho: free[rho]-centered(n, rho) for rho in parts}


@cache
def low_terms(e, w, extra):
    # Euler product on the marked alphabet, logarithmically differentiated
    # in the excess variable. extra=False excludes fully marked slots.
    if not e:
        return int(not w)
    total = 0
    for m in range(1, e+1):
        for j in range(1, e//m+1):
            total += m*low_terms(e-j*m, w, extra)
        for r, j, u, count in subtraction(w):
            if j*m <= e and r <= m+int(extra) and (m > 1 or r != 1):
                total += m*count*low_terms(e-j*m, u, extra)
    v, rem = divmod(total, e)
    assert rem == 0
    return v


@cache
def low(e, p, h):
    return decompose(list(partitions(p, h)),
                     lambda w: low_terms(e, w, True)-low_terms(e, w, False))


def test(a, b, h):
    dmax = a+b
    shapes = [list(partitions(d, h)) for d in range(dmax+1)]
    source = plethysm(a, b, shapes)
    target = plethysm(b, a, shapes)
    counts = Counter()
    for d in range(dmax+1):
        parts = shapes[d]
        ka = site_kernel(a, parts)
        kb = site_kernel(b, parts)
        upper = decompose(parts, lambda w: sum(orbits(w, 1, d)[b+1:b+2]))
        e = d-b-1
        for rho in parts:
            assert min(ka[rho], kb[rho]) >= 0
            assert target[rho]-source[rho] == ka[rho]-kb[rho] >= 0
            counts['all'] += 1
            counts['beyond'] += int(d > 3*a and source[rho] > 0)
            if e < 0:
                assert not kb[rho]
                continue
            p = sum(rho[1:])
            if p <= a:
                exact = low(e, p, h-1)[rho[1:]]
                assert kb[rho] == exact, (a, b, rho, kb[rho], exact)
                counts['low'] += int(exact > 0)
            else:
                assert kb[rho] <= upper[rho] <= ka[rho]
                counts['high'] += int(upper[rho] > 0)
    print(a, b, h, counts['all'], counts['beyond'], counts['low'], counts['high'])
    for rho in [(b, a), (b-1, a-1, 2), (b-1,)+(2,)*((a+1)//2)]:
        if sum(rho) == dmax and rho in source and a >= 4:
            print('  endpoint', rho, 'S T Ka Kb', source[rho], target[rho], ka[rho], kb[rho])


if __name__ == '__main__':
    print('a b max-height shapes positive-source-beyond-3a low-demand high-demand')
    for args in [(3, 7, 10), (3, 8, 11), (4, 9, 6), (4, 10, 6),
                 (5, 11, 5), (5, 12, 5), (5, 16, 3), (6, 13, 4),
                 (6, 14, 4), (7, 15, 3), (8, 17, 3)]:
        test(*args)
