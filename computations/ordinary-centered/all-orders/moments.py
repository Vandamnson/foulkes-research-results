"""Check the exceptional short part on ten integer frames.

Work in the square-zero algebra on the seven q variables, retaining
the Taylor coefficient through degree two in the receiver parameter.
This does not use the moment length argument or a symbolic determinant.
"""
from functools import cache
from itertools import product
from random import Random

assert __debug__
m = 7
d = m+1
a = d+1
r = 5
mask = (1 << m)-1
bit = 1 << m
one = {0: 1}


def add(*args):
    out = {}
    for p in args:
        for j, val in p.items():
            out[j] = out.get(j, 0)+val
    return {i: v for i, v in out.items() if v}


def scale(p, c):
    return {i: c*v for i, v in p.items() if c*v}


def multiply(*args):
    out = one
    for arg in args:
        result = {}
        for j, y in arg.items():
            for i, x in out.items():
                if not i & j & mask and i+j < 3*bit:
                    result[i+j] = result.get(i+j, 0)+x*y
        out = {i: v for i, v in result.items() if v}
    return out


def site(x, w, i):
    others = [j for j in range(d) if j != i]
    T = {0: 1, **{1 << u: -1 for u in range(m)}}
    prefactor = multiply(*([T]*(a-r)))
    values = []
    for u, j in enumerate(others):
        A = {0: w[j]-w[i], bit: -1,
             **{1 << l: w[k]-w[j] for l, k in enumerate(others)}}
        values.append([multiply(A, {0: x[j][t], 1 << u: x[i][t]})
                       for t in range(3)])

    @cache
    def p(letters):
        return add(*(multiply(*(row[t] for t in letters)) for row in values))

    # 0,1,2 index scalar, first mark, second mark.
    # Attach each mark to the square, the single, or a free sum.
    # The tenth option is both marks together in a free sum.
    for c, e in list(product(range(3), repeat=2))+[(3, 3)]:
        A, B = (0, 0), (0,)
        factor = one
        if c == 3:
            factor = p((1, 2))
        else:
            for t, j in [(1, c), (2, e)]:
                if j == 0:
                    A += (t,)
                elif j == 1:
                    B += (t,)
                else:
                    factor = multiply(factor, p((t,)))
        H = multiply(factor, add(multiply(p(A), p(B)), scale(p(A+B), -1)))
        # Only the two positive receiver orders in the final product.
        c1 = c2 = 0
        for j, v in prefactor.items():
            c1 += v*H.get(mask-j+bit, 0)
            c2 += v*H.get(mask-j+2*bit, 0)
        # Constant coefficient in xi. The Taylor coefficient c2 already
        # contains the division by two. Omit the common nonzero denominator.
        yield (a-r+1)*c1-(a-r+2)*w[i]*c2
    p.cache_clear()


def frame(rng):
    x = [[rng.randint(-3, 3) for _ in range(3)] for j in range(d)]
    for j in (1, 2):
        x[-1][j] = -sum(v[j] for v in x[:-1])
    w = [rng.randint(-5, 5) for j in range(d)]
    return x, w


def determinant(matrix):
    A = [row[:] for row in matrix]
    sign = old = 1
    n = len(A)
    for i in range(n-1):
        if A[i][i] == 0:
            p = next(j for j in range(i+1, n) if A[j][i])
            A[i], A[p] = A[p], A[i]
            sign *= -1
        for j in range(i+1, n):
            for k in range(i+1, n):
                A[j][k], rem = divmod(A[j][k]*A[i][i]-A[j][i]*A[i][k], old)
                assert rem == 0
        old = A[i][i]
    return sign*A[-1][-1]


if __name__ == '__main__':
    rng = Random(751)
    matrix = []
    for trial in range(10):
        x, w = frame(rng)
        matrix.append([sum(col) for col in zip(*(site(x, w, i) for i in range(d)))])
    assert all(len(row) == 10 for row in matrix)
    det = determinant(matrix)
    assert det
    print('a=9 r=5 two distinct marks')
    for row in matrix:
        print(' '.join(map(str, row)))
    print('determinant', det)
