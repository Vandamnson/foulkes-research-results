"""Check the strict family and every index of the smaller tableau intervals."""
from itertools import combinations
from math import comb,prod
from random import Random
from increments import det
assert __debug__


def bounds(a,L,k):
    M = a-L
    return 2*a-L-1+M+k*(k-1),2*a-L-1+k*M


def parameters(N):
    a = 1<<N
    b,L,D,q = a+1,a//3,a//N,2*N*N+1
    p = (q-1)*(L-2)+1
    B = q+3+a*D
    assert a*b-B-p>=B>=q
    assert 2*B<=L*(L-2*q)
    assert p+q-2>2*(L-1) and B>1
    assert b-3-(q-1)-2*D>=0
    assert B-(q-2)==5+a*D and 2*D<=a-L
    lo,hi = bounds(a,L,2*D)
    assert lo<=5+a*D<=hi


def word(a,L,k,S):
    # Subset of 1,...,M-1 of size k-1 giving the desired sum.
    M = a-L
    rem = S-(2*a-L-1)-M-2*comb(k,2)
    selected = list(range(1,k))
    for j in range(k-2,-1,-1):
        inc = min(rem,M-k)
        selected[j] += inc
        rem -= inc
    assert rem==0 and len(set(selected))==k-1
    w = []
    for i in range(1,a):
        w.append(1)
        if i in selected:
            w.append(2)
        if i==M:
            w.extend([2]*(M-k+1))
    w.append(3)
    counts = [0,0,0]
    for c in w:
        counts[c-1] += 1
        assert counts[0]>=counts[1]>=counts[2]
    assert counts==[a-1,M,1]
    assert sum(i for i in range(1,len(w)) if w[i]>w[i-1])==S


def vector(X):
    a = len(X[0])
    def minor(I):
        return det([[X[row][j] for j in I] for row in range(len(I))])
    return sum(minor(I)*prod(minor(J) for J in combinations(I,2))*
               prod(X[0][j]**3 for j in range(a) if j not in I)
               for I in combinations(range(a),3))


def check_vector(a):
    X = [[j**r for j in range(1,a+1)] for r in range(3)]
    assert vector(X)==sum(prod((j-i)**2 for i,j in combinations(I,2))
                           for I in combinations(range(1,a+1),3))>0
    rng = Random(a)
    X = [[rng.randint(-7,7) or 3 for j in range(a)] for r in range(3)]
    value = vector(X)
    assert value
    for i,m in enumerate((3*a-5,4,1)):
        Y = [row.copy() for row in X]
        Y[i] = [-2*x for x in Y[i]]
        assert vector(Y)==(-2)**m*value
        for l in range(i):
            Y[i] = [x+3*y for x,y in zip(X[i],X[l])]
            assert vector(Y)==value
    for j in range(a):
        Y = [row.copy() for row in X]
        for row in Y:
            row[j] *= -3
        assert vector(Y)==-27*value
    perm = list(range(a))
    rng.shuffle(perm)
    assert vector([[row[i] for i in perm] for row in X])==value


if __name__=="__main__":
    for N in range(128,1025):
        parameters(N)
    print("size and index bounds for 128 through 1024 checked")
    count = 0
    for a in range(6,31):
        L = a//3
        for k in range(2,a-L+1):
            lo,hi = bounds(a,L,k)
            for S in range(lo,hi+1):
                word(a,L,k,S)
                count += 1
    print("tableaux constructed and checked",count)
    for a in range(3,13):
        check_vector(a)
    print("highest polynomial on 3 through 12 sites checked")
