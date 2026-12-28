"""Check the six- and eight-position relations on actual matching sets."""
from collections import Counter
from itertools import permutations, combinations, product
from math import prod
from fractions import Fraction as Q

assert __debug__


def matching(pairs):
    return tuple(sorted(tuple(sorted(e)) for e in pairs))


def matchings(L):
    if not L:
        yield ()
        return
    for y in L[1:]:
        for M in matchings([x for x in L[1:] if x != y]):
            yield ((L[0], y),)+M


def permute(M, x, y):
    return matching(tuple(y if j == x else x if j == y else j for j in e) for e in M)


def relations(n, L):
    for rest in combinations(range(n), n-4):
        for fixed in matchings(list(rest)):
            yield [int(set(fixed) <= set(M)) for M in L]


def rank(m):
    basis = {}
    for v in m:
        a = list(map(Q, v))
        for i in range(len(a)):
            if not a[i]:
                continue
            if i not in basis:
                basis[i] = [x/a[i] for x in a]
                break
            x = a[i]
            a = [u-x*v for u, v in zip(a, basis[i])]
    return len(basis)


def six():
    L = list(matchings(list(range(6))))
    R = list(relations(6, L))
    D = []
    for M in L:
        terms = Counter()
        for directions in product((0, 1), repeat=3):
            left = [e[j] for e, j in zip(M, directions)]
            right = [e[1-j] for e, j in zip(M, directions)]
            for p in permutations(range(3)):
                s = prod(1 if p[i] < p[j] else -1 for i, j in combinations(range(3), 2))
                terms[matching((left[i], right[p[i]]) for i in range(3))] += s
        for N in L:
            assert terms[N] == {0: 2, 1: -4, 3: 8}[len(set(N) & set(M))]
        D.append([terms[N]-24*(N == M) for N in L])
    assert rank(R) == rank(R+D)
    print("six positions", len(L), "matchings; fixed-edge rank", rank(R),
          "rank with determinant differences", rank(R+D))


def eight():
    L = list(matchings(list(range(8))))
    R = list(relations(8, L))
    for M in L:
        T = Counter(permute(M, x, y) for x,y in combinations(range(8), 2))
        T[M] += 8
        rel = [r for r in R if r[L.index(M)]]
        assert [T[N] for N in L] == [2*sum(col) for col in zip(*rel)]
    print("eight positions", len(L), "matchings; exchange checks", len(L),
          "abstract relation rank", rank(R))


def branches():
    from crosscheck import shapes
    full = used = low = 0
    for d in shapes(24, 12, 6, 0):
        if sum(h < 2 for h in d) != 3:
            continue
        full += 1
        x = [h-2 for h in d[:9]]
        E = sum(x)
        assert 3 <= E <= 6 and sum(d[9:]) == 6-E
        for T in combinations(range(9), 3):
            X = sum(x[i] for i in T)
            if X <= 2 or (X == 3 and max(x[i] for i in T) == 1 and E > 3):
                if X <= 2:
                    assert E-X-d[9:].count(0) == 3-X >= 1
                    assert max(x[i] for i in T) <= 2
                else:
                    assert E-X == d[9:].count(0) >= 1
                low += 1
                continue
            R = set(range(9))-set(T)
            for U in combinations(sorted(R), 3):
                assert min(max(x[i] for i in S) for S in (U,R-set(U))) < max(x[i] for i in T)
                used += 1
    print("last branch", full, "lists", used, "strict decreases", low, "end cases")


if __name__ == "__main__":
    six()
    eight()
    branches()
