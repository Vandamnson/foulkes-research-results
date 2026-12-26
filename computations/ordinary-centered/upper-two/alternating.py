"""Alternating decomposition and polarization on paired diagonal pencils."""
from itertools import combinations
from math import comb, prod
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def parts(n,N,bound):
    if n==0:
        if N==0:
            yield ()
        return
    for m in range(min(bound,N),-1,-1):
        for rest in parts(n-1,N-m,m):
            yield (m,)+rest


def dim(lam):
    return prod(Q(lam[i]-lam[j]+j-i,j-i) for i,j in combinations(range(len(lam)),2))


def test(n,N):
    count = 0
    total = 0
    for a in parts(n,N,N):
        d = tuple(N-b for b in reversed(a) for _ in range(2))
        assert sum(d)==(2*n-2)*N
        total += dim(d)
        j = a[-1]
        z = N-n*j
        assert all(d[2*i]==(n-1)*j+z-(a[n-i-1]-j) for i in range(n))
        count += 1
    assert total==comb(comb(2*n,2)+N-1,N)
    return count


def poly(d):
    p = [1]
    for i,s in enumerate(d):
        for _ in range(s):
            p = [a+(i+1)*b for a,b in zip(p+[0],[0]+p)]
    return {i:x for i,x in enumerate(p)}


def pencil(n,columns):
    degrees = {(0,)*n}
    for j in columns:
        # All choices arise as coefficients of products of principal
        # minors after applying the same Vandermonde change on both halves.
        degrees = {tuple(a+(i in J) for i,a in enumerate(d))
                   for d in degrees for J in combinations(range(n),j)}
    r = rank([poly(d) for d in sorted(degrees)])
    assert r==1+sum(columns)
    return r


if __name__ == "__main__":
    total = sum(test(n,N) for n in range(2,8) for N in range(12))
    print("72 dimension identities with",total,"summands")
    ranks = [pencil(n,c) for n in range(2,9)
             for c in [(1,),(n-1,),(1,n-1),(n-1,n-1),(1,n-1,n-1)]]
    print("binary pencil products",len(ranks),"maximum rank",max(ranks))
