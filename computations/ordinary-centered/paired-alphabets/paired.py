"""Super Schur specialization and the first-column estimate by skew determinants."""
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import prod
from strips import parts, transpose, principal
assert __debug__


@cache
def h(q, k):
    return Q(0) if k < 0 else 1/prod((1-q**r for r in range(1, k+1)), start=Q(1))


@cache
def skew(a, b, q):
    # Ordinary Jacobi-Trudi with rational elimination.
    if any(i > j for i, j in zip(b, a)) or len(b) > len(a):
        return Q(0)
    n = len(a)
    b = b+(0,)*(n-len(b))
    mat = [[h(q, a[i]-i-b[j]+j) for j in range(n)] for i in range(n)]
    ans = Q(1)
    for j in range(n):
        if not mat[j][j]:
            return Q(0)
        u = mat[j][j]
        ans *= u
        for i in range(j+1, n):
            if mat[i][j]:
                f = mat[i][j]/u
                for k in range(j+1, n):
                    mat[i][k] -= f*mat[j][k]
    return ans


@cache
def super_value(a, q):
    t = transpose(a)
    return prod(((q**i+q**j)/(1-q**(w+t[j]-i-j-1))
                 for i, w in enumerate(a) for j in range(w)), start=Q(1))


def contained(p, limit=None):
    if not p or not limit and limit is not None:
        yield ()
        return
    for i in range(min(p[0], limit or p[0])+1):
        for t in contained(p[1:], i):
            yield ((i,)+t if i else t)


def check(p, q):
    R = len(p)
    t = transpose(p)
    mass = [Q(0)]*(R+1)
    for u in contained(p):
        wt = principal(u, q)*skew(t, transpose(u), q)
        assert wt >= 0
        mass[len(u)] += wt
    val = super_value(p, q)
    assert sum(mass) == val == super_value(t, q)
    rest = tuple(i-1 for i in p if i > 1)
    cr = super_value(rest, q)
    bound = [principal((1,)*j, q)*h(q, R-j)*cr for j in range(R+1)]
    assert all(w <= z for w, z in zip(mass, bound))
    for j in range(R):
        assert bound[j+1]*(1-q**(j+1)) == bound[j]*q**j*(1-q**(R-j))
    ratio = prod((1-q**(R-i))/(1-q**(R-i+x-1)) for i, x in enumerate(p))
    assert val >= sum(bound)*ratio*q**sum(p)
    return len(mass)


if __name__ == "__main__":
    for q in [Q(3, 7), Q(10, 11)]:
        count = heights = 0
        for n in range(12):
            for p in parts(n):
                heights += check(p, q)
                count += 1
        print("q", q, "super specializations", count, "first column comparisons", heights)
