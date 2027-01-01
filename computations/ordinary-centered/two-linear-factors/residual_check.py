"""Lower bounds on ranks in characteristic zero via deterministic finite-field minors.

Independent of highest-vector routines. The first check evaluates actual
factorizations of forms on a full monomial weight basis. The second check
takes the slot raising operators directly on contingency matrices.
"""
from functools import lru_cache
from random import Random
import numpy as np

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")

P = 1009
rng = Random(108326)


@lru_cache(None)
def powers(t, h):
    if h == 1:
        return ((t,),)
    return tuple((j,) + q for j in range(t + 1)
                 for q in powers(t - j, h - 1))


def matrices(rows, cols, floor=0, symmetric=False):
    if not rows:
        assert not any(cols)
        yield ()
        return
    if len(rows) == 1:
        if not symmetric or powers(rows[0], len(cols)).index(cols) >= floor:
            yield (cols,)
        return
    seq = powers(rows[0], len(cols))
    for j in range(floor, len(seq)):
        row = seq[j]
        rem = tuple(t - u for t, u in zip(cols, row))
        if min(rem) < 0:
            continue
        for tail in matrices(rows[1:], rem, j if symmetric else 0, symmetric):
            yield (row,) + tail


def multiply_linear(g, linear):
    out = {}
    for mon, c in g.items():
        for i, r in enumerate(linear):
            w = list(mon)
            w[i] += 1
            w = tuple(w)
            out[w] = (out.get(w, 0) + c * r) % P
    return out



def rank(A):
    t = 0
    for j in range(A.shape[1]):
        candidates = np.flatnonzero(A[t:, j])
        if not len(candidates):
            continue
        k = t + candidates[0]
        A[[k, t]] = A[[t, k]]
        row = A[t, j:] * pow(int(A[t, j]), -1, P) % P
        A[t + 1:, j:] -= A[t + 1:, j, None] * row[None, :]
        A[t + 1:, j:] %= P
        t += 1
    return t


def samples(a, b, k, weight):
    h = len(weight)
    assert sum(weight) == a * b and 0 <= k <= b
    mons = powers(b, h)
    lookup = dict(zip(mons, range(len(mons))))
    cols = [[lookup[row] for row in M]
            for M in matrices((b,) * a, weight, symmetric=True)]
    n = len(cols)
    A = []
    for _ in range(n + 8):
        Q = {u: rng.randrange(P) for u in powers(b-k, h)}
        for _ in range(k):
            Q = multiply_linear(Q, [rng.randrange(P) for j in range(h)])
        A.append([Q[w] for w in mons])
    A = np.array(A, dtype=np.int64)
    B = np.ones((n + 8, n), dtype=np.int64)
    for js in zip(*cols):
        B = B * A[:, js] % P
    r = rank(B)
    print("forms", (a, b), "weight", weight, "linear factors", k,
          "rank at least", r, "of", n, flush=True)
    return n - r



def move(M, i, j):
    for k, n in enumerate(M[j]):
        if n:
            T = [list(row) for row in M]
            T[j][k] -= 1
            T[i][k] += 1
            yield tuple(tuple(row) for row in T), n


def lie_check(r, weight, nullity):
    """Test three simultaneous determinant conditions on one four-slot weight."""
    bank = {}
    n = 0
    for M in matrices((r+1, r, r, r), weight):
        n += 1
        v = {}
        for i in (1, 2, 3):
            rest = [j for j in range(4) if j != i]
            for j in rest:
                if j == 0:
                    continue
                # Both directions between slot 0 and each other available slot.
                for s, t in ((0,j), (j,0)):
                    for H, c in move(M, i, 0):
                        for N, d in move(H, s, t):
                            key = (i, s, t, N)
                            v[key] = v.get(key, 0) + c*d
        while v:
            key = max(v)
            a = v[key] % P
            if not a:
                del v[key]
            elif key not in bank:
                inverse = pow(a, -1, P)
                bank[key] = {k: y*inverse % P for k,y in v.items() if y % P}
                break
            else:
                for k, y in bank[key].items():
                    v[k] = (v.get(k,0) - a*y) % P
                    if not v[k]:
                        del v[k]
    print("slots", r, weight, "rank at least", len(bank), "of", n, flush=True)
    assert n - len(bank) == nullity



if __name__ == "__main__":
    for r in (1, 2, 3):
        lie_check(r, (r+1,r,r,r), 1)
        lie_check(r, (r+1,r+1,r,r-1), 0)

    for a,b,wt in [(3,3,(3,3,3)), (4,4,(4,4,4,4)), (4,5,(7,7,6)),
                   (5,5,(9,8,8)), (5,5,(14,7,2,2)), (5,6,(18,6,6)),
                   (6,6,(26,5,5)), (7,7,(39,5,5))]:
        assert samples(a,b,b-a+2,wt) == 0

    # An actual singular canonical weight from the order-five example.
    assert samples(5,5,3,(14,7,2,2)) == 0
    assert samples(5,5,5,(14,7,2,2)) == 1
