"""Eliminate directly in the full cumulant basis for every three-site source."""
from collections import Counter
from functools import cache
from math import comb
from generators import Poly, variables


@cache
def moment(x, y):
    # Select the block of a distinguished occurrence. Singletons are zero.
    if x+y == 0:
        return Poly(1)
    ans = Poly()
    for i in range(int(x > 0), x+1):
        for j in range(int(x == 0), y+1):
            if i+j < 2:
                continue
            count = (comb(x-1, i-1)*comb(y, j) if x else comb(y-1, j-1))
            ans += Poly({((i,j),): count})*moment(x-i, y-j)
    return ans


@cache
def product_moments(sites):
    if not sites:
        return Poly(1)
    return moment(*sites[0])*product_moments(sites[1:])


def cumulants(poly, n):
    weights = Counter()
    for m, x in poly.items():
        sites = tuple(sorted((m.count(i), m.count(n+i)) for i in range(n)))
        weights[sites] += x
    ans = Counter()
    for sites, x in weights.items():
        if x:
            for p, c in product_moments(sites).items():
                ans[p] += x*c
    return Poly(ans)


def orders(rows):
    # The pivot lengths record the filtration dimensions including cancellations.
    pivots = {}
    for row in rows:
        while row:
            m = max(row, key=lambda v: (len(v), v))
            if m not in pivots:
                pivots[m] = row
                break
            row = pivots[m][m]*row - row[m]*pivots[m]
        assert row
    return sorted(map(len, pivots))


x0, x1, x2, y0, y1, y2 = variables(6)
x = [x0, x1, x2]
y = [y0, y1, y2]
D = x0*(y1-y2)+x1*(y2-y0)+x2*(y0-y1)
delta = (x0-x1)*(x0-x2)*(x1-x2)
U = 3*sum(i**2 for i in x)-sum(x)**2
V = sum((3*i-sum(x))**3 for i in x)


@cache
def check(C, L, d):
    pairs = [((d-3*s)//2, s) for s in range(d//3+1) if (d-3*s)%2 == 0]
    if not pairs:
        return 0
    common = D**C*delta**(2*L+C%2)
    polys = [common*(U**i*V**s) for i, s in pairs]
    rows = [cumulants(p, 3) for p in polys]
    expected = sorted(C+C%2+3*L+i+s for i, s in pairs)
    assert orders(rows) == expected, (C, L, d, expected)
    return len(pairs)


def test():
    W = 3*sum(a*b for a, b in zip(x,y))-sum(x)*sum(y)
    Z = sum((3*a-sum(x))**2*(3*b-sum(y)) for a,b in zip(x,y))
    Y = 3*sum(b*b for b in y)-sum(y)**2
    assert 3*D**2 == U*Y-W**2
    assert 27*D*delta == W*V-U*Z
    print('two polarized determinant identities verified')
    total = 0
    for b in range(3, 11):
        counts = Counter()
        for C in range(b+1):
            c = b-C-2*(C%2)
            for B in range(C, (3*b-C)//2+1):
                q = B-C-3*(C%2)
                L = max(0, (q-c+1)//2)
                d = q-6*L
                if min(q, c, d) < 0:
                    continue
                dim = check(C, L, d)
                if dim:
                    counts[dim] += 1
        print('b', b, 'nonzero shapes', sum(counts.values()), 'by dimension', sorted(counts.items()))
        total += sum(counts.values())
    print('checked all orders for', total, 'nonzero shapes')


if __name__ == '__main__':
    test()
