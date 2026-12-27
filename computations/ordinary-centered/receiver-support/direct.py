"""Test both frame equations directly on all five multilinear letters.

Use ordinary scalar evaluations, Fourier coefficient extraction and
inclusion-exclusion. No moment coefficient formulas are used.
"""
from itertools import permutations
from random import Random

import numpy as np

P = 12289
a, r, m = 11, 5, 9
d = m+1
N = 16
omega = pow(11, (P-1)//N, P)
assert __debug__ and pow(omega, N, P) == 1 and pow(omega, N//2, P) != 1
assert 0 <= m < N and m+N > a+r


def parts(n):
    if not n:
        yield ()
        return
    for par in parts(n-1):
        yield par + ((n-1,),)
        for i in range(len(par)):
            yield par[:i] + (par[i]+(n-1,),) + par[i+1:]


columns = list(parts(r))
assert len(columns) == 52
lookup = {part: i for i, part in enumerate(columns)}
actions = [[lookup[tuple(sorted(tuple(sorted(perm[l] for l in block))
                                 for block in part))]
            for part in columns] for perm in permutations(range(r))]


def rules():
    # Set the q's on a chosen subset equal to the same parameter.
    # On alternating over subsets only monomials using every q survive.
    # Fourier extraction at degree m then gives the squarefree coefficient.
    queries = []
    weights = []
    for b in range(1 << m):
        for i in range(N):
            v = pow(omega, i, P)
            queries.append([v*((b >> j) & 1) for j in range(m)])
            weights.append((-1)**(m-b.bit_count())*pow(v, -m, P)*pow(N, -1, P) % P)
    q = np.array(queries, dtype=np.int64)
    t = (1-q.sum(axis=1)) % P
    wt = np.array(weights, dtype=np.int64)
    for _ in range(a-r):
        wt = wt*t % P
    assert int(wt.sum()) % P == 0
    return q, t, wt


def multiply(f, g):
    # Value, first derivative and second derivative with respect to w_i.
    x, y, z = f
    u, v, w = g
    return x*u % P, (x*v+y*u) % P, (x*w+2*y*v+z*u) % P


def evaluate(rng, q, t, wt):
    X = np.array([[rng.randrange(P) for _ in range(d)] for _ in range(r)],
                 dtype=np.int64)
    X[:, -1] = -X[:, :-1].sum(axis=1) % P
    w = np.array([rng.randrange(P) for _ in range(d)], dtype=np.int64)
    out = np.zeros((2, len(columns)), dtype=np.int64)
    for i in range(d):
        keep = [j for j in range(d) if i != j]
        shifted = (t[:, None]*w[keep] - w[i] + (q @ w[keep])[:, None]) % P
        letters = []
        for row in X:
            v = (row[keep] + q*row[i]) % P
            letters.append((v*shifted % P, -v, 0))
        vals, moments = {}, {}
        for block in sorted({b for part in columns for b in part}, key=len):
            product = letters[block[0]]
            if len(block) > 1:
                product = multiply(product, vals[block[1:]])
            vals[block] = product
            moments[block] = tuple(x.sum(axis=1) % P if isinstance(x, np.ndarray) else x
                                   for x in product)
        for j, part in enumerate(columns):
            v = (1, 0, 0)
            for block in part:
                v = multiply(v, moments[block])
            first, second = int(wt @ v[1]) % P, int(wt @ v[2]) % P
            # Multiply by 2(a-r+1) to clear the derivative coefficient.
            out[0, j] += 2*(a-r+1)*first - (a-r+2)*w[i]*second
            out[1, j] -= (a-r+2)*second
    return out % P


def reduce_row(pivots, row):
    row = row.copy()
    for j in range(len(row)):
        if not row[j]:
            continue
        if j in pivots:
            row = (row-row[j]*pivots[j]) % P
        else:
            pivots[j] = row*pow(int(row[j]), -1, P) % P
            break


def run():
    rng = Random(20261227)
    data = rules()
    print("a r m prime Fourier_order =", a, r, m, P, N)
    print("input partitions =", len(columns), "letter permutations =", len(actions))
    pivots = [{}, {}, {}]
    print("frames   constant_rank   shift_rank   joint_rank")
    for step in range(1, 10):
        rows = evaluate(rng, *data)
        for i in range(2):
            for perm in actions:
                reduce_row(pivots[i], rows[i, perm])
                reduce_row(pivots[2], rows[i, perm])
        print(step, *(len(p) for p in pivots))
        if len(pivots[2]) == len(columns):
            break
    assert len(pivots[2]) == len(columns)


if __name__ == "__main__":
    run()
