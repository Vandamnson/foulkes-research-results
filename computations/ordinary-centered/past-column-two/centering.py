"""Finite checks for the three largest sites in Section 6 of Proof.md."""
from itertools import permutations, combinations_with_replacement
from math import comb
from random import Random
P = 1_000_003


def wedge_sign(seq):
    return (-1) ** sum(x > y for i, x in enumerate(seq) for y in seq[i + 1:])


def rank_columns(columns):
    pivots = {}
    count = 0
    for col in columns:
        count += 1
        col = {k: x % P for k, x in col.items() if x % P}
        while col:
            pivot = min(col)
            if pivot not in pivots:
                inv = pow(col[pivot], -1, P)
                pivots[pivot] = {k: x*inv % P for k, x in col.items()}
                break
            c = col[pivot]
            for k, x in pivots[pivot].items():
                y = (col.get(k, 0) - c*x) % P
                if y:
                    col[k] = y
                else:
                    col.pop(k, None)
    return count, len(pivots)


def triple(total, h):
    x = total // 3
    a = x - 5, x, total - (2*x-5)
    m = h//3, (h+1)//3, (h+2)//3
    u = tuple(a[i]-m[i]-m[(i-1) % 3] for i in range(3))
    assert sum(m) == h and sum(u) == total-2*h
    assert min(u) >= 0 and u[1]-u[0] >= 4 and u[2]-u[1] >= 4
    return u, m


def triple_coefficients():
    """Expand the first two potentially nonzero coefficients in all six terms."""
    permutations3 = [(perm, wedge_sign(perm)) for perm in permutations(range(3))]
    tests = second = 0
    for total in range(30, 600):
        for h in range((total-24)//2+1):
            u, m = triple(total, h)
            for sign in (0, 1):
                coeff = [0, 0]
                for perm, sgn in permutations3:
                    p, _, r = [u[i] for i in perm]
                    factor = (sgn ** (sign+sum(m))) * (-1)**r
                    for i in (0, 1):
                        k = u[0]+i-p
                        if 0 <= k <= r:
                            coeff[i] += factor*comb(r, k)
                assert any(coeff), (total, h, sign)
                tests += 1
                second += (coeff[0] == 0)
    print('Centered triple coefficient tests', tests, 'including', second, 'first-order cancellations')


def all_prefix_test(sign):
    """Restrict a simultaneous family directly by substituting x5 = -(x1+...+x4).
    For each two-site profile use the full binary lower module and every
    selected triple highest vector. The six profiles include one pair with the same top sum.
    """
    rng = Random(187102 + sign)
    profiles = tuple(combinations_with_replacement(range(1, 4), 2))
    columns = []
    for d, e in profiles:
        M = 68 - d - e
        for h in (0, 1, (M-30)//2):
            u, m = triple(M, h)
            for i in range(d+1):
                for j in range(e+1):
                    if d == e and (i > j or (sign and i == j)):
                        continue
                    columns.append((d, e, i, j, u, m))
    families = [{} for _ in columns]
    orders = [(perm, wedge_sign(perm)**sign) for perm in permutations(range(5))]
    for r in range(len(columns)+8):
        vectors = [(rng.randrange(P), rng.randrange(P)) for _ in range(4)]
        vectors += [tuple(-sum(a) % P for a in zip(*vectors))]
        xy = {(t, d, i): pow(x,i,P)*pow(y,d-i,P) % P
              for t,(x,y) in enumerate(vectors) for d in range(1,4) for i in range(d+1)}
        xpow = [[pow(x,i,P) for i in range(40)] for x,y in vectors]
        minors = [[[(pow((x*z-y*w) % P,k,P)) for k in range(16)]
                   for w,z in vectors] for x,y in vectors]
        for ci,(d,e,i,j,u,m) in enumerate(columns):
            value = 0
            for (p,q,x,y,z), eps in orders:
                ordinary = xy[p,d,i]*xy[q,e,j]*xpow[x][u[0]]*xpow[y][u[1]]*xpow[z][u[2]]
                wedge = minors[x][y][m[0]]*minors[y][z][m[1]]*minors[z][x][m[2]]
                value += eps * ordinary * wedge
            families[ci][r] = value % P
    n, rank = rank_columns(families)
    print('Five-site centered test, sign parity', sign, 'profiles', len(profiles),
          'columns', n, 'rank', rank, 'modulo', P)
    assert n == rank


if __name__ == '__main__':
    triple_coefficients()
    for sign in (0, 1):
        all_prefix_test(sign)
