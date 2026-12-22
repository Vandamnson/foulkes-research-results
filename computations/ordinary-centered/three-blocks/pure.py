"""A concrete gap-four factor invisible in all five placements.

Take four vertices. Use complete graph multiplicities (x,y,z) on opposing
edge pairs, so each vertex sees x+y+z=4 of the eight labelled columns.
Take the product of the four corresponding 4-minors squared and symmetrize.
All endpoint tests here are unnormalized by a common factor within a row.
"""
from functools import cache, reduce
from itertools import combinations, permutations
from math import gcd
from random import Random

assert __debug__
C = tuple(range(8))
B = tuple(range(4))
types = ((4,0,0), (3,1,0), (2,2,0), (2,1,1))


def edges(t):
    cols = [edge for i, mult in enumerate(t) for edge in
            ((0,i+1),tuple(j for j in B if j not in (0,i+1)))
            for _ in range(mult)]
    ans = tuple(tuple(i for i, col in enumerate(cols) if v in col) for v in B)
    assert all(len(a) == 4 for a in ans)
    return ans


def sign(p):
    return (-1)**sum(a > b for i,a in enumerate(p) for b in p[i+1:])


terms = [(p,sign(p)) for p in permutations(B)]


@cache
def choices(edge, fixed):
    # Use a bit per matrix entry. Fixed columns are distinct unit vectors.
    must = dict(zip(fixed, B))
    return [(sum(1 << (4*i+v) for i,v in zip(edge,p) if i not in must),s)
            for p,s in terms if all(i not in must or must[i] == v
                                    for i,v in zip(edge,p))]


def squarefree(es, fixed=()):
    # Each term has the full requested total degree. Keeping only squarefree
    # terms forces the unique full product on the unfixed columns at the end.
    table = {0:1}
    for edge in es:
        for _ in range(2):
            new = {}
            opts = choices(edge, fixed)
            for mask, value in table.items():
                for m, s in opts:
                    if not mask & m:
                        key = mask | m
                        new[key] = new.get(key,0) + value*s
            table = {m:v for m,v in new.items() if v}
    full = sum(15 << (4*i) for i in set().union(*es) if i not in fixed)
    assert set(table) <= {full}
    return table.get(full,0)


def sample(seed, es):
    # Independent evaluation, averaging by explicit permutations.
    rng = Random(seed)
    mat = [[rng.randrange(-3,4) for _ in B] for _ in C]
    minors = {}
    for I in combinations(C,4):
        a,b,c,d = (mat[i] for i in I)
        v = sum(s*a[p[0]]*b[p[1]]*c[p[2]]*d[p[3]] for p,s in terms)
        minors[frozenset(I)] = v*v
    ans = [0]*len(es)
    for pi in permutations(C):
        for i, family in enumerate(es):
            v = 1
            for e in family:
                v *= minors[frozenset(pi[j] for j in e)]
            ans[i] += v
    return ans


def dot(a,b):
    return sum(u*v for u,v in zip(a,b))


if __name__ == "__main__":
    es = [edges(t) for t in types]
    print("multiplicities", types)
    assert squarefree((B,B)) == 576
    print("det4^4 squarefree coefficient", squarefree((B,B)))
    tests = []
    for j in range(5):
        # Column permutations give the same total for each chosen subset.
        # Changing basis-vector order gives the same coefficient by det^8.
        row = [sum(squarefree(f, F) for F in combinations(C,j)) for f in es]
        print("fixed",j,row,flush=True)
        if 0 < j < 4:
            assert not any(row)
        tests.append(row)
    A, B4 = tests[0], tests[4]
    evaluations = [sample(seed, es) for seed in (3, 5)]
    for i,j,l in combinations(range(4),3):
        x = [0]*4
        for u,v,w in [(i,j,l),(j,l,i),(l,i,j)]:
            x[u] = A[v]*B4[w] - A[w]*B4[v]
        if not any(x):
            continue
        x = [a//reduce(gcd,x) for a in x]
        values = [dot(x, ev) for ev in evaluations]
        if any(values):
            assert all(dot(x, row) == 0 for row in tests)
            print("integer linear combination",x)
            print("five coefficients", [dot(x, row) for row in tests])
            print("two unnormalized evaluations",values)
            break
    else:
        raise AssertionError("no nonzero combination")
