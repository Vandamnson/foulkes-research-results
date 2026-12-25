"""Direct positive example for r=3, m=2 and N divisible by four."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import prod
from random import Random

P = 10009
assert all(P % i for i in range(2, 101))
rng = Random(178891)


def solve(X):
    A = [[v % P for v in row] for row in X]
    det = 1
    for i in range(len(X)):
        j = next((j for j in range(i, len(X)) if A[j][i]), None)
        if j is None:
            return 0, A
        if i != j:
            det = -det
            A[i], A[j] = A[j], A[i]
        u = A[i][i]
        det = det*u % P
        A[i] = [x*pow(u, -1, P) % P for x in A[i]]
        for k in range(len(X)):
            if k != i:
                A[k] = [(x-A[k][i]*y) % P for x, y in zip(A[k], A[i])]
    return det, A


def test(e, N, sparse, v=0):
    n, s = N+3, 3-e
    a = n+int(e == 0)
    c = a+1+e
    assert N % 4 == 0 and c == N+5
    L = 1
    while True:
        words = list(combinations_with_replacement(range(L), s))
        if len(words) >= N-v:
            break
        L += 1
    words = sorted(words, key=lambda t: t[::-1])[:N-v]
    words.extend((0,)*(s-1)+(i,) for i in range(L, L+v))
    L += v
    wt = [sum(v.count(i) for v in words) for i in range(L)]
    wt[0] += 3*(s+2)
    lam = [c+x for x in wt]+[c]*(a-3-L)
    assert sum(lam) == a*(a+1) and sorted(lam, reverse=True) == lam
    q = L+4 if sparse else n
    X = [[rng.randrange(1, P) for _ in range(L)] for _ in range(n)]
    Y = [[rng.randrange(1, P) for _ in range(3)] for _ in range(n)]
    tau = [rng.randrange(1, P) for i in range(q)]+[0]*(n-q)
    A = [[X[i][j]*tau[i] for i in range(n)] for j in range(L)]
    det, Ainv = solve(A)
    assert det
    for i in range(L):
        Y[i] = [-sum(Ainv[i][u]*Y[u][v] for u in range(L, n)) % P for v in range(3)]
    assert all(sum(A[j][i]*Y[i][u] for i in range(n)) % P == 0
               for u in range(3) for j in range(L))

    @lru_cache(None)
    def bracket(t):
        return solve([Y[i] for i in t])[0]

    @lru_cache(None)
    def block(t):
        return prod(bracket(u) for u in combinations(t, 3)) % P

    @lru_cache(None)
    def sym(t):
        if not t:
            return 1
        return sum(block((t[0],)+u)*sym(tuple(i for i in t[1:] if i not in u))
                   for u in combinations(t[1:], 3)) % P

    H = [[prod(x[i] for i in v) % P for v in words] for x in X]
    total = 0
    for I in combinations(range(q), 3):
        J = tuple(i for i in range(n) if i not in I)
        extra = prod(X[i][0]**(s+2)*tau[i]**2 for i in I)
        mon = solve([H[i] for i in J])[0]
        total += (-1)**(sum(I)-3)*mon*extra*bracket(I)**5*sym(J)
    assert total % P
    print("a b s L", a, a+1, s, L, "lambda", tuple(lam),
          "tail", v, "independent sites", n-q, "value", total % P)


for e in (0, 1):
    for N in (8, 12):
        test(e, N, False)
        test(e, N, True)
    test(e, 12, False, 3)
    test(e, 12, True, 3)
