"""Evaluate (10) after imposing the equations, including sparse restrictions."""
from random import Random
from itertools import combinations
from functools import lru_cache

P = 10009
assert all(P % d for d in range(2, 101))
rng = Random(62252)


def eliminate(matrix):
    a = [list(row) for row in matrix]
    det = 1
    for i in range(len(a)):
        k = next((j for j in range(i, len(a)) if a[j][i] % P), None)
        if k is None:
            return 0, a
        if k != i:
            det = -det
            a[i], a[k] = a[k], a[i]
        u = a[i][i] % P
        det = det*u % P
        a[i] = [v*pow(u, -1, P) % P for v in a[i]]
        for j in range(len(a)):
            if i != j:
                a[j] = [(x-a[j][i]*y) % P for x, y in zip(a[j], a[i])]
    return det, a


def check(a, E, sparse):
    n, N = a-1, a-3
    pairs = [(i, j) for j in range(a) for i in range(j+1)][:N]
    L = pairs[-1][1]+1
    s = int(E != 0)
    X = [[rng.randrange(1, P) for _ in range(L)] for _ in range(n)]
    Y = [[rng.randrange(1, P) for _ in range(2+s)] for _ in range(n)]
    A = [[x[i]*y[j] % P for x, y in zip(X, Y)] for i in range(L) for j in range(2+s)]
    m = len(A)
    d, B = eliminate(A)
    assert d
    q = m+4+E if sparse else n
    assert m < q <= n
    free = [rng.randrange(1, P) for i in range(q-m)]+[0]*(n-q)
    tau = [-sum(x*t for x, t in zip(row[m:], free)) % P for row in B]+free
    assert all(tau[:q]) and all(sum(x*t for x, t in zip(row, tau)) % P == 0 for row in A)

    def wedge(i, j):
        return (Y[i][0]*Y[j][1]-Y[i][1]*Y[j][0]) % P

    @lru_cache(None)
    def Q(S):
        if not S:
            return 1
        return sum(wedge(S[0], j)**2*Q(S[1:i]+S[i+1:]) for i, j in enumerate(S) if i) % P

    total = 0
    for i, j in combinations(range(q), 2):
        S = tuple(k for k in range(n) if k != i and k != j)
        H, _ = eliminate([[X[k][f]*X[k][l] for f, l in pairs] for k in S])
        u = 0
        for r, k in enumerate(S):
            v = (eliminate([Y[i], Y[j], Y[k]])[0]**2 if E else wedge(i, k)*wedge(j, k))
            u += v*Q(S[:r]+S[r+1:])
        c = 2+E//2
        val = (tau[i]*tau[j])**c * (X[i][0]*X[j][0])**(2+c)
        total += (-1)**(i+j-1)*val*H*wedge(i, j)**3*u
    assert total % P != 0
    print('a', a, 'E', E, 'L', L, 'retained sites', q, 'independent quadratics', n-q,
          'value', total % P)
    Q.cache_clear()


for a, E in ((8, 0), (18, 0), (18, 2)):
    check(a, E, False)
check(18, 0, True)
check(24, 0, True)
