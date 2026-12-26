"""Numerical identities over Q on charts of alternating forms."""
from fractions import Fraction
from itertools import combinations
from random import Random


def coord(a,word):
    if len(set(word)) != len(word): return 0
    return (-1)**sum(i>j for i,j in combinations(word,2))*a[tuple(sorted(word))]


def det(A):
    A = [list(map(Fraction,row)) for row in A]
    d = 1
    for i in range(len(A)):
        j = next((j for j in range(i,len(A)) if A[j][i]),None)
        if j is None: return 0
        if i != j:
            A[i],A[j] = A[j],A[i]
            d = -d
        d *= A[i][i]
        for j in range(i+1,len(A)):
            if not A[j][i]: continue
            t = A[j][i]/A[i][i]
            for l in range(i,len(A)): A[j][l] -= t*A[i][l]
    return d


def shear(a,ops):
    a = a.copy()
    for i,j,c in ops:
        for S in a:
            if i in S and j not in S:
                a[S] += c*coord(a,tuple(j if u==i else u for u in S))
    return a


def check(m,b):
    rng = Random(m+100*b)
    basis = tuple(range(m+b))
    P = basis[:m]
    a = {S:rng.randrange(-7,8) for S in combinations(basis,m)}
    x = a[P] = 11
    ops = []
    for i in basis[m:]:
        for j in P:
            word = P[:j]+(i,)+P[j+1:]
            ops.append((i,j,-Fraction(coord(a,word),x)))
    y = shear(a,ops)
    undo = [(i,j,-c) for i,j,c in reversed(ops)]
    assert shear(y,undo) == a and y[P] == x
    a0 = shear({S:x*int(S==P) for S in a},undo)
    # Independent check of the inverse image of the pivot as a single wedge.
    A = [[int(i==j) for j in P] for i in basis]
    for i,j,c in undo: A[i][j] += c
    assert all(x*det([A[i] for i in S]) == a0[S] for S in a)
    count = 0
    for S,v in y.items():
        outside = [i for i in S if i>=m]
        assert (x**b*v).denominator == 1
        if len(outside)<2:
            if S!=P: assert v==0
            continue
        i,j = outside[:2]
        rows = P+(i,j)
        cols = [tuple(u for u in P if u!=l) for l in P]
        cols += [tuple(u for u in S if u!=l) for l in (i,j)]
        minor = det([[coord(y,(l,)+J) for J in cols] for l in rows])
        assert abs(minor)==abs(x**m*v**2)
        assert (minor*x**(2*(b-1))).denominator == 1
        count += 1
    assert count == len(a)-1-m*b
    return count


if __name__ == "__main__":
    for m in range(2,9):
        print("m",m,"chart minors for 2,3,4 extra positions",
              [check(m,b) for b in range(2,5)])
