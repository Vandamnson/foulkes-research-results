"""A second exact witness for (4,5) using only products of differences."""
from itertools import combinations, combinations_with_replacement, permutations
from collections import Counter
from math import prod

assert __debug__


def triangle(s, t, u):
    return (t[0]-s[0])*(u[1]-s[1])-(t[1]-s[1])*(u[0]-s[0])


def value(W, A):
    triples, edges = A
    r = 0
    for w in permutations(W):
        t = 1
        for i,j,k in triples:
            t *= triangle(w[i],w[j],w[k])
        for i,j in edges:
            t *= w[i][0]-w[j][0]
        r += t
    return r


def edges(code):
    return tuple((int(z[0]),int(z[1])) for z in code.split())


def row(w):
    assert tuple(map(sum, zip(*w)))==(0,0)
    values = []
    for n,code in [
        (4,"01 01 02 13 23 23"),
        (4,"01 01 03 13 23 23"),
        (5,"01 01 23 23 34 34"),
        (5,"01 01 34 34 34 34"),
        (5,"03 03 13 13 24 24"),
    ]:
        triple = ((0,1,2),)*2
        e = edges(code)
        assert len(e)==6
        assert max(sum(i in pair for pair in triple+e) for i in range(n))<=9-n
        values.append(value(w+[(0,0)]*(n-4),(triple,e)))
    return values


def sign(s):
    return (-1)**sum(i>j for i,j in combinations(s,2))


def determinant(M):
    return sum(sign(s)*prod(M[i][j] for i,j in enumerate(s))
               for s in permutations(range(len(M))))


def multiplicity(n, d):
    # Count the weights of the monomial multiset basis, then apply the
    # three-variable Weyl alternant at (10,8,2).
    triples = [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
    weights = Counter(tuple(map(sum,zip(*X))) for X in
                      combinations_with_replacement(triples,n))
    return sum(sign(s)*weights[tuple(x+j-i for i,(x,j) in
               enumerate(zip((10,8,2),s)))] for s in permutations(range(3)))


if __name__=="__main__":
    P = [
        [(0,-2),(-2,2),(0,1),(2,-1)],
        [(1,2),(0,-1),(-1,0),(0,-1)],
        [(-2,-2),(1,1),(-2,2),(3,-1)],
        [(1,0),(-2,-1),(-2,2),(3,-1)],
        [(1,-1),(1,2),(1,-1),(-3,0)],
    ]
    print("multiplicities",multiplicity(4,5),multiplicity(5,4))
    assert (multiplicity(4,5),multiplicity(5,4))==(2,3)
    M = [row(w) for w in P]
    print("matrix modulo 7")
    for z in M:
        print(*(x%7 for x in z))
    d = determinant(M)
    print("determinant",d,"modulo 7",d%7)
    assert d%7==4
