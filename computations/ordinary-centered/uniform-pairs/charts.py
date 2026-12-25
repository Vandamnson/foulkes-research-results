"""Row equations from paired-sites/rows.py with extra tests for several charts."""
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


for l in (1, 2, 3, 4, 6):
    n = l+3
    for _ in range(10):
        Q = []
        for h in range(3*l):
            a = [[rng.randrange(P) for j in range(n)] for i in range(n)]
            Q.append([[(a[i][j]-a[j][i]) % P for j in range(n)] for i in range(n)])
        T = eye(n)
        for i in range(1 if l > 1 else 0, n):
            for j in range(l+1):
                T[i][j] = rng.randrange(1, P)
        s = rng.randrange(1, P)
        T[0][0] = s
        if l > 1:
            inverse([row[1:l+1] for row in T[1:l+1]])
        else:
            inverse([row[:2] for row in T[:2]])
        target = eye(n)
        if l == 1:
            target[0][:2] = T[0][:2]
            target[1][:2] = T[1][:2]
        else:
            target[0][0] = s
            for j in range(1, l+1):
                target[j][j] = pow(s, -1, P)
        for offset in range(0, 3*l, l):
            forms = Q[offset:offset+l]
            L = normalize(forms, l)
            assert product(normalize(move(T, forms), l), T) == product(target, L)
            for j in range(l):
                shifted = forms.copy()
                shifted[j] = move(eye(n), [forms[j]], s)[0]
                col = eye(n)
                if l > 1:
                    col[j+1][j+1] = pow(s, -1, P)
                assert normalize(shifted, l) == product(col, L)
            # Evaluate at diagonal pivots, keeping only the base pairs.
            diag = [[[0]*n for _ in range(n)] for j in range(l)]
            expected = eye(n)
            for j in range(l):
                v = rng.randrange(1, P)
                diag[j][0][1+j] = v
                diag[j][1+j][0] = -v % P
                if l > 1:
                    expected[j+1][j+1] = pow(v, -1, P)
            assert normalize(diag, l) == expected
    print("l", l, "30 charts, row covariance, individual column scales, diagonal restriction")
