"""The recorded transfer in (7), on even price grids with odd cuts allowed."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import prod
assert __debug__


def dot(p, x):
    return sum(a*b for a, b in zip(p, x))


def points(p, v):
    return [x for x in product(*(range(v//a+1) for a in p)) if dot(p, x) <= v]


def transfer(p, u, v, h, x, y):
    r = min(h, v-u-h)
    if dot(p, y) <= v-r:
        return x, y, 0
    s = 0
    for i, a in enumerate(p):
        q = s+a*(y[i]-x[i])
        if q >= r:
            b = (r-s+a-1)//a
            assert 1 <= b <= y[i]-x[i]
            return (y[:i]+(x[i]+b-1,)+x[i+1:],
                    x[:i]+(y[i]-b,)+y[i+1:], i+1)
        s = q
    raise AssertionError("missed crossing")


def recover(p, u, v, h, X, Y, record):
    if not record:
        return X, Y
    i = record-1
    r = min(h, v-u-h)
    b = -((dot(p, X[:i])-dot(p, Y[:i])-r)//p[i])
    return Y[:i]+(X[i]+1-b,)+X[i+1:], X[:i]+(Y[i]+b,)+Y[i+1:]


def check():
    stats = Counter()
    for l in range(1, 5):
        for p in combinations_with_replacement((2, 4, 6, 8), l):
            totals = [len(points(p, v)) for v in range(19)]
            for v in range(19):
                for u in range(v+1):
                    for h in range(v-u+1):
                        a = totals[u]*totals[v]
                        b = totals[u+h]*totals[v-h]
                        assert a <= (l+1)*b
                        stats["count inequalities"] += 1
                        stats["factor one fails"] += a > b
            for i, j in product(p, repeat=2):
                for v in range(i+j, 19):
                    assert totals[v-i-j]*totals[v] <= (l+1)*totals[v-i]*totals[v-j]
                    stats["repeated and simultaneous shifts"] += 1
    for p in ((2,), (4, 2), (2, 2, 4), (6, 4, 2), (4, 2, 6, 4)):
        levels = [points(p, i) for i in range(12)]
        for v in range(12):
            for u in range(v+1):
                for h in range(v-u+1):
                    low, high = sorted((u+h, v-h))
                    outputs = set()
                    for x, y in product(levels[u], levels[v]):
                        X, Y, i = transfer(p, u, v, h, x, y)
                        assert dot(p, X) <= low and dot(p, Y) <= high and min(X+Y) >= 0
                        assert recover(p, u, v, h, X, Y, i) == (x, y)
                        outputs.add((X, Y, i))
                        stats["recorded pairs"] += 1
                        stats["crossings after first coordinate"] += i > 1
                        stats["negative preceding difference"] += i > 1 and dot(p, y[:i-1]) < dot(p, x[:i-1])
                    assert len(outputs) == prod((len(levels[u]), len(levels[v])))
    assert min(stats.values()) > 0
    for k, v in sorted(stats.items()):
        print(k, v)


if __name__ == "__main__":
    check()
