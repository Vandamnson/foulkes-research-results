"""Check degree allowances, endpoint arithmetic and specializations of (18)."""
from math import factorial, isqrt
from random import Random

rng = Random(7129)
lists = critical = 0
for g in tuple(range(1, 16))+(20, 30, 40, 50, 100):
    d = g+2
    cutoff = 4 if d == 3 else d*(d-1)
    for L in range(1, 31):
        for delta in range(int(g == 1), 2*L+2*(g+1)+1):
            H = 8*L+3*(g+1)-delta
            bound = (9*d-6)*H+3+3*(d-1)*(2*cutoff-1)
            if g == 1:
                assert bound <= 168*L+150
                if delta == 2:
                    assert bound == 168*L+129
            b = bound | 1
            assert b-g >= 3*L+4
            for p in (0, 1):
                free = b-g-p-L
                for ones in (0, L, 2*L):
                    units = 2*b-delta-2*free+ones
                    if units < 0:
                        continue
                    # Every available unit creates its own exceptional free column.
                    # Put all L doubled indices in degree two to minimize k.
                    k = free-ones-units-L
                    assert k >= 0
                    h = b-k
                    assert h <= H
                    critical += int(h == H)
                    r = 2*h+3
                    j = r+2*(cutoff-2)
                    t = (k-r)//3
                    assert t >= (d-1)*(h+j) and t >= d*(d-1)
                    lists += 1
print('degree lists', lists, 'attaining H', critical)

# Constant coefficient alone can be zero on a valid binary input.
# Test alternating determinants in the binary chart at L=1, positive sites.
def determinant(m):
    sign = prev = 1
    for i in range(len(m)-1):
        pivot = next((r for r in range(i, len(m)) if m[r][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            m[i], m[pivot] = m[pivot], m[i]
            sign = -sign
        for k in range(i+1, len(m)):
            for l in range(i+1, len(m)):
                t = m[i][i]*m[k][l]-m[k][i]*m[i][l]
                assert t % prev == 0
                m[k][l] = t//prev
        prev = m[i][i]
    return sign*m[-1][-1]


for top in (2, 3):
    exp = [(i, j-i) for j in range(1, top+1) for i in range(j+1)]
    m = len(exp)-1
    R = [tuple(rng.randrange(1, 12) for j in range(m)) for i in range(2)]
    direction = [rng.randrange(1, 12) for j in range(m)]
    values = []
    for t in range(2*sum(x+y for x, y in exp)+1):
        C = [int(i == 0)+t*w for i, w in enumerate(direction)]
        X = [1]+[-x for x in C]
        Y = [[sum(w*z for w, z in zip(row, C))]+list(row) for row in R]
        assert all(sum(x*y for x, y in zip(X, row)) == 0 for row in Y)
        A = [[(x*q)**u*(y*q)**v for u, v in exp] for x, y, q in zip(*Y, X)]
        values.append(determinant(A))
    # Recover the full low-to-high coefficients by integer Lagrange interpolation.
    n = len(values)-1
    coeff = [0]*(n+1)
    for i, w in enumerate(values):
        f = [1]
        for j in range(n+1):
            if j != i:
                f = [a-j*b for a, b in zip([0]+f, f+[0])]
        for k, x in enumerate(f):
            coeff[k] += x*w*(-1)**(n-i)*factorial(n)//(factorial(i)*factorial(n-i))
    q = next(j for j, x in enumerate(coeff) if x)
    assert q > 0 and all(sum(x*t**j for j, x in enumerate(coeff)) == factorial(n)*v
                         for t, v in enumerate(values))
    print('positive chart, sites', m+1, 'first order', q)

a = 57000
assert (2*(a+1-129)-168)**2 >= 168**2*(8*a+1)
assert 2*a > 168**2
L = (isqrt(8*a+1)-1)//2
if L*(L+1) < 2*a:
    L += 1
print('a', a, 'excess length', L, 'required b', 168*L+129, 'actual b', a+1)
