"""Direct comparison of the two ideals at one X row and balanced site degrees."""
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cubic-projection'))
from quotient import rank


def weak(m, n):
    if n < 0:
        return
    if m == 1:
        yield (n,)
        return
    for i in range(n+1):
        for v in weak(m-1, n-i):
            yield (i,)+v


def basis(m, excess, y, w):
    for extra, Y, W in product(weak(m, excess), weak(m, y), weak(m, w)):
        X = tuple(2+t-a-b for t, a, b in zip(extra, Y, W))
        if min(X) >= 0:
            yield X, Y, W


@lru_cache(None)
def last(v):
    # Substitute minus the sum of the first m-1 variables for the last.
    terms = Counter({v[:-1]: 1})
    for j in range(v[-1]):
        t = Counter()
        for w, c in terms.items():
            for i in range(len(w)):
                t[w[:i]+(w[i]+1,)+w[i+1:]] -= c
        terms = t
    return terms


def restrictions(U):
    for x, y, w in U:
        yield {(u, v, z): a*b*c for u, a in last(x).items()
               for v, b in last(y).items() for z, c in last(w).items()}


def relations(m, excess, y, w):
    for j in range(3):
        for word in basis(m, excess-1, y-int(j == 1), w-int(j == 2)):
            v = word[j]
            yield {word[:j]+(v[:i]+(v[i]+1,)+v[i+1:],)+word[j+1:]: 1
                   for i in range(m)}


for m, y, w in ((5, 1, 0), (6, 1, 0), (7, 1, 1), (8, 1, 1)):
    for excess in (0, 1):
        U = list(basis(m, excess, y, w))
        s = rank(relations(m, excess, y, w))
        t = rank(restrictions(U))
        assert s+t == len(U)
        print('sites y W excess', m, y, w, excess, 'relations', s, 'restriction', t,
              'total', len(U))
# The same statement would fail with only two sites.
small = list(basis(2, 0, 1, 0))
assert rank(restrictions(small)) == 1 and len(small) == 2
print('two sites, one missing dimension at excess zero')
