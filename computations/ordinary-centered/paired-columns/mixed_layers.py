"""Exact tests of the two simultaneous projections in Section 14."""
from collections import Counter
from itertools import combinations_with_replacement as words
from random import Random
from shears import M, eliminate, merge

assert __debug__


def trial(p):
    # D = p even. Use the middle catalecticant to obtain P and its derivative.
    rng = Random(123+p)
    ground = {w: rng.randrange(1, M) for w in words(range(p), p)}
    half = list(words(range(p), p//2))
    l = len(half)
    u = l
    _, det, inv = eliminate([[ground[merge(x, y)] for x in half] for y in half])
    assert det
    gradient = Counter()
    for i, x in enumerate(half):
        for j, y in enumerate(half):
            gradient[merge(x, y)] += inv[j][i]
    assert sum(ground[w]*gradient[w] for w in ground) % M == l
    out = []
    for positive in (True, False):
        labels = list(words(range(p), p-1 if positive else p+1))
        lift = []
        response = []
        for i in range(p):
            if positive:
                lift.append([(v.count(i)+1)*gradient[merge(v, (i,))]*pow(u, -1, M) % M
                             for v in labels])
                response.append([ground[merge(v, (i,))] for v in labels])
            else:
                def remove(v):
                    j = v.index(i)
                    return v[:j]+v[j+1:]
                lift.append([gradient[remove(v)]*pow(l+u, -1, M) % M if i in v else 0
                             for v in labels])
                response.append([v.count(i)*ground[remove(v)] % M if i in v else 0
                                 for v in labels])
        for i, row in enumerate(lift):
            for j, col in enumerate(response):
                assert sum(a*b for a, b in zip(row, col)) % M == int(i == j)
        def project(x):
            coeff = [sum(a*b for a, b in zip(row, x)) % M for row in lift]
            return [(v-sum(a*r[j] for a, r in zip(coeff, response))) % M
                    for j, v in enumerate(x)]
        for _ in range(10):
            x = [rng.randrange(M) for _ in labels]
            shift = [rng.randrange(M) for _ in range(p)]
            y = [(v+sum(a*r[j] for a, r in zip(shift, response))) % M
                 for j, v in enumerate(x)]
            assert project(x) == project(y) == project(project(y))
        out.append(len(labels)-p)
    print("p", p, "l = u", l, "surviving labels", *out)


def bookkeeping():
    count = 0
    for p in range(4, 40):
        for e in range(p, 4*p+1):
            for s in range(e-p+1):
                w = e-p+s
                b, l = p**10+1, p**4
                n = b-(l+1)*(w+s)
                k = (p-1)*w+(p+1)*s
                total = p*(b+1)-e
                assert n > 0 and p*n+k == total-p*l*(w+s)
                assert (p*n+k-(p-1)*e) % p == 0
                count += 1
    print("core and central degree checks", count)


if __name__ == "__main__":
    for p in (4, 6):
        trial(p)
    bookkeeping()
