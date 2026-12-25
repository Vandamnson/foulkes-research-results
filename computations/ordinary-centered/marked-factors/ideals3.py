"""One X letter with column minimum s and equal X,Y degrees, at r=s."""
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cubic-projection"))
from quotient import rank


def weak(m, n):
    if n >= 0:
        if m == 1:
            yield (n,)
        else:
            for i in range(n+1):
                for v in weak(m-1, n-i):
                    yield (i,)+v


def basis(m, s, extra, rest):
    for degrees in weak(m, extra):
        for Y in product(*(weak(m, n) for n in rest)):
            first = tuple(s+d-sum(row[i] for row in Y) for i, d in enumerate(degrees))
            if min(first) >= 0:
                yield (first,)+Y


@lru_cache(None)
def eliminate(v):
    # For each of the Y rows, eliminate the last balanced variable.
    terms = Counter({v[:-1]: 1})
    for _ in range(v[-1]):
        out = Counter()
        for w, c in terms.items():
            for i in range(len(w)):
                out[w[:i]+(w[i]+1,)+w[i+1:]] -= c
        terms = out
    return tuple(terms.items())


def image(words):
    for word in words:
        col = {}
        for row in product(*(eliminate(v) for v in word)):
            value = 1
            for v, c in row:
                value *= c
            col[tuple(v for v, c in row)] = value
        yield col


def relations(m, s, extra, rest):
    for i in range(len(rest)+1):
        tail = tuple(x-int(i == j+1) for j, x in enumerate(rest))
        for w in basis(m, s, extra-1, tail):
            v = w[i]
            yield {w[:i]+(v[:j]+(v[j]+1,)+v[j+1:],)+w[i+1:]: 1 for j in range(m)}


for s, m, rest in [(3, 7, (1, 0)), (3, 7, (1, 1)), (3, 9, (0, 0, 1)), (4, 9, (1, 0, 0))]:
    E = sum(rest[s-1:])
    assert m >= s+E+1+1+len(rest)
    for extra in (0, 1):
        U = list(basis(m, s, extra, rest))
        M = rank(relations(m, s, extra, rest))
        N = rank(image(U))
        print("minimum sites other weights excess", s, m, rest, extra, "ambient relations image",
              len(U), M, N)
        assert len(U) == M+N
