"""Check the row trace, translations, equivariance and free mixed coordinates."""
from itertools import combinations
from random import Random

rng = Random(912205)


def wedge(a, b):
    return [a[i]*b[j]-a[j]*b[i] for i, j in pairs]


def trace(L):
    t = [0]*k
    for s, (i, j) in enumerate(pairs):
        t[j] += L[i][s]
        t[i] -= L[j][s]
    return t


def clean(L):
    v = trace(L)
    return [[(k-1)*x-y for x, y in zip(r, wedge(I[i], v))]
            for i, r in enumerate(L)]


for k in (3, 4, 5, 6, 9, 11, 15):
    I = [[int(i == j) for j in range(k)] for i in range(k)]
    pairs = list(combinations(range(k), 2))
    chosen = {(i, i+1) for i in range(0, k-1, 2)}
    if k % 2:
        chosen.add((0, k-1))
    assert len(chosen) == (k+1)//2
    for _ in range(30):
        L = [[rng.randrange(-10, 11) for p in pairs] for j in range(k)]
        v = [rng.randrange(-10, 11) for i in range(k)]
        W = [wedge(r, v) for r in I]
        assert trace(W) == [(k-1)*x for x in v]
        assert clean(L) == clean([[x+y for x, y in zip(r, w)] for r, w in zip(L, W)])
        assert not any(trace(clean(L)))
        a, b = rng.sample(range(k), 2)
        h = rng.randrange(2, 25)
        cols = [r[:] for r in I]
        cols[a][b] += h

        def change(X):
            S = [wedge(cols[i], cols[j]) for i, j in pairs]
            Y = [[sum(x*y for x, y in zip(r, col)) for col in zip(*S)] for r in X]
            Y[a] = [x-h*y for x, y in zip(Y[a], Y[b])]
            return Y

        assert change(clean(L)) == clean(change(L))
        # Cancel the trace while leaving all unchosen columns intact.
        M = [r[:] for r in L]
        for j, x in enumerate(trace(M)):
            c = next(p for p in sorted(chosen) if j in p)
            i = sum(c)-j
            M[i][pairs.index(c)] -= x*(1 if i < j else -1)
        assert not any(trace(M))
        assert all(r[j] == s[j] for r, s in zip(M, L)
                   for j, p in enumerate(pairs) if p not in chosen)
    print("k, pivots, columns for trace", k, len(pairs), len(chosen), "30 exact tests")
