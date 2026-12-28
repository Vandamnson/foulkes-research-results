"""Checks for block sizes, path shortening, and the extra receiver."""
from collections import Counter
from itertools import product, combinations
from random import Random
from math import prod

assert __debug__


def sizes():
    groups = []
    for sizes in product(range(2, 9), repeat=3):
        for tail in ([(n,) for n in range(2, 9)] if sum(sizes) == 6 else [()]):
            B = sizes+tail
            v = sum(B)
            p = v+v%2
            assert 8 <= p <= 24 and v+len(B) >= p+2
            assert sum(B[:-1]) <= 16
            groups.append(B)
    print("groups", len(groups), "largest", max(map(sum,groups)),
          "before a last choice", max(sum(g[:-1]) for g in groups))


def chain():
    rng = Random(4233)
    tests = 0
    for n in range(3, 12):
        for closed in (False, True):
            for _ in range(100):
                z = [(rng.randint(-10,10), rng.randint(-10,10)) for _ in range(n+2)]

                def pair(i,j):
                    return z[i][0]*z[j][1]-z[i][1]*z[j][0]

                def walk(X):
                    return prod(pair(i,j) for i, j in zip(X,X[1:]))

                def reduce(X):
                    if len(X) < 5:
                        return walk(X)
                    s, i, j, k = X[:4]
                    parity = (walk((i,j,i))*reduce((s,k)+X[4:])
                              -walk((i,k,i))*reduce((s,j)+X[4:])
                              +walk((j,k,j))*reduce((s,i)+X[4:])
                              +walk((i,j,k,i))*reduce((s,)+X[4:]))
                    assert parity % 2 == 0
                    return parity//2

                X = tuple(range(n+1))+(0 if closed else n+1,)
                assert walk(X) == reduce(X)
                tests += 1
    print("path reductions", tests)


def packet():
    # Each interior block is a union of four-point products of minors.
    # Each triple omitted in the output must make a distinct choice unless
    # it contains the receiver.
    def assignments(triples, receiver):
        states = Counter({frozenset(): 1})
        for triple in triples:
            if receiver in triple:
                continue
            out = Counter()
            for occ, m in states.items():
                for j in triple:
                    if j not in occ:
                        out[occ | {j}] += m
            states = out
            if not states:
                break
        return states

    checks = 0
    for L in ((8,8,8), (8,12,16), (12,12,12), (24,24,24)):
        n = sum(L)
        r = n+6
        triples = []
        j = 0
        for i, p in enumerate(L):
            for x in range(j, j+p, 4):
                triples.extend(combinations(range(x,x+4), 3))
            triples += [(r,j,j+1), (n+i,j+1,j+2)]
            j += p
        assert len(triples) == r
        for receiver in range(r+1):
            results = assignments(triples,receiver)
            if receiver == r:
                assert results == {frozenset(range(n+3)): 9**(n//4)}
            else:
                assert not results
            checks += 1
    print("block and receiver checks",checks)


if __name__ == "__main__":
    sizes()
    chain()
    packet()
