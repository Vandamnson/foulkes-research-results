"""Exact rank of the augmented list for b = 4,6,8.  No representation library."""
from math import prod

POINTS = {
    4: [
        [(-1, -4), (4, -4), (-2, -1)],
    ],
    6: [
        [(4, 2), (0, 1), (0, -2), (4, 0), (-3, -4)],
        [(-1, 2), (2, 0), (4, 1), (2, -2), (4, -4)],
        [(-2, -1), (-2, 4), (4, -1), (1, 4), (-3, -3)],
    ],
    8: [
        [(-4, 4), (-3, 4), (-1, 2), (1, 4), (0, -2), (0, -3), (0, 2)],
        [(1, 0), (-3, 1), (0, -4), (-1, -3), (-1, -3), (4, 3), (2, -3)],
        [(-3, 2), (-4, -3), (2, 2), (3, 0), (4, -2), (2, -1), (4, -3)],
        [(-1, 2), (-1, -2), (-2, 3), (-3, 4), (3, -4), (3, 3), (-3, 4)],
        [(3, 4), (3, 1), (2, 4), (-2, -4), (-1, -3), (-4, 3), (2, 3)],
        [(-3, 0), (-2, 3), (0, 3), (2, 0), (-2, 3), (3, 0), (0, -4)],
    ],
}



def parts(n, lo=2):
    if not n:
        yield ()
    for x in range(lo, n+1):
        for mu in parts(n-x, x):
            yield (x,) + mu


def multiply(A, B):
    # The variables s_i square to zero, sets of labels are bit masks.
    C = {}
    for i, x in A.items():
        for j, y in B.items():
            if not i & j:
                C[i | j] = C.get(i | j, 0) + x*y
    return {k:v for k,v in C.items() if v}


def add(A, B):
    for j, y in B.items():
        A[j] = A.get(j, 0) + y


def row(w, mu):
    b = len(w)
    L = range(b)
    h = [[x*v-y*u for u,v in w] for x,y in w]
    K = sum(h[u][i]**2*h[l][u]*prod(h[j][i] for j in L if j not in (i,u,l))
            for i in L for u in L for l in L if len({i,u,l}) == 3)
    result = [0]*len(mu)
    for r in L:
        J = [i for i in L if i != r]
        m = sum(1 << i for i in J)
        powers = [{} for t in range(b+1)]
        for i in J:
            v = {1 << j:h[i][j] for j in J if i != j}
            v[0] = -h[i][r]
            arg = multiply({0:1, 1 << i:1}, v)
            A = {0:1}
            for t in range(1,b+1):
                A = multiply(A, arg)
                add(powers[t], A)
        for j, shape in enumerate(mu):
            A = {0:1}
            for t in shape:
                A = multiply(A, powers[t])
            result[j] += A.get(m, 0)
    assert not result[-1] and mu[-1] == (b,)
    return result[:-1]+[K]


def determinant(A):
    if len(A) == 1:
        return A[0][0]
    return sum((-1)**i*x*determinant([z[:i]+z[i+1:] for z in A[1:]])
               for i,x in enumerate(A[0]))


def main():
    for b in (4,6,8):
        mu = [x for x in parts(b) if x != (2,)*(b//2)]
        rows = []
        for tail in POINTS[b]:
            w = tail + [tuple(-sum(c) for c in zip(*tail))]
            rows.append(row(w,mu))
        assert len(rows)==len(mu)
        D = determinant(rows)
        print('b =',b,'columns',mu[:-1],'+ K, determinant =',D,flush=True)
        assert D


if __name__ == '__main__':
    main()
