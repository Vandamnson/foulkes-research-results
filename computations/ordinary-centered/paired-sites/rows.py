"""Check the row normalizations as transformations on every row index."""
from random import Random

P = 1000003
rng = Random(641020)


def eye(n):
    return [[int(i == j) for i in range(n)] for j in range(n)]


def product(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) % P for col in cols]
            for row in a]


def inverse(a):
    n = len(a)
    b = [r+s for r, s in zip(a, eye(n))]
    for i in range(n):
        h = next(j for j in range(i, n) if b[j][i])
        b[h], b[i] = b[i], b[h]
        b[i] = [x*pow(b[i][i], -1, P) % P for x in b[i]]
        for h in range(n):
            if h != i:
                b[h] = [(x-b[h][i]*y) % P for x, y in zip(b[h], b[i])]
    return [r[n:] for r in b]


def move(A, Q, s=1):
    return [product(product(A, [[s*x % P for x in row] for row in q]), zip(*A))
            for q in Q]


def normalize(Q, l):
    n = len(Q[0])
    L = eye(n)
    if l > 1:
        A = inverse([[q[0][i] for q in Q[:l]] for i in range(1, l+1)])
        for i in range(l):
            L[i+1][1:l+1] = A[i]
        M = move(L, Q)
        L[1][0] = -M[1][1][2] % P
        for j in range(2, l+1):
            L[j][0] = M[0][1][j]
    M = move(L, Q)
    C = eye(n)
    for v in range(l+1, n):
        for j in range(l):
            C[v][j+1] = -M[j][0][v]*pow(M[j][0][j+1], -1, P) % P
    L = product(C, L)
    M = move(L, Q)
    for v in range(l+1, n):
        L[v][0] = (L[v][0]+M[0][1][v]*pow(M[0][0][1], -1, P)) % P
    M = move(L, Q)
    if l > 1:
        assert [q[0][1:l+1] for q in M[:l]] == eye(l)
        assert not any(M[0][1][2:l+1]) and not M[1][1][2]
    for v in range(l+1, n):
        assert not any(q[0][v] for q in M[:l]) and not M[0][1][v]
    return L


for l in (1, 2, 3, 4, 6, 8):
    n = l+3
    for _ in range(15):
        Q = []
        for h in range(l+2):
            a = [[rng.randrange(P) for j in range(n)] for i in range(n)]
            Q.append([[(a[i][j]-a[j][i]) % P for j in range(n)] for i in range(n)])
        L = normalize(Q, l)
        assert normalize(move(L, Q), l) == eye(n)
        T = eye(n)
        for i in range(1 if l > 1 else 0, n):
            for j in range(l+1):
                T[i][j] = rng.randrange(1, P)
        s = rng.randrange(1, P)
        T[0][0] = s
        coeff = product(normalize(move(T, Q), l), T)
        target = eye(n)
        if l == 1:
            target[0][:2] = T[0][:2]
            target[1][:2] = T[1][:2]
        else:
            target[0][0] = s
            for j in range(1, l+1):
                target[j][j] = pow(s, -1, P)
        assert coeff == product(target, L)
        # A site rescaling has the inverse factor only on the Z indices.
        target = eye(n)
        if l > 1:
            for j in range(1, l+1):
                target[j][j] = pow(s, -1, P)
        assert normalize(move(eye(n), Q, s), l) == product(target, L)
    print("l", l, "two later rows, 15 normalization, covariance and site scaling checks")
