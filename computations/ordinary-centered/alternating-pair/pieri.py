"""Dimension check for the skew-power and dual Pieri decomposition in five rows."""
from math import comb
from fractions import Fraction
from itertools import combinations


def pieces(L,M):
    for e in range(L//2+1):
        d=L-e
        for s in range(e,d+1):
            for t in range(e+1):
                u=L-M-s-t
                if u<=0:
                    yield (d+M,s+M,e+M,t+M,u+M)


def dim(w):
    ans=Fraction(1)
    for i,j in combinations(range(len(w)),2):
        ans*=Fraction(w[i]-w[j]+j-i,j-i)
    assert ans.denominator==1 and ans>0
    return int(ans)


if __name__=="__main__":
    for L in range(16):
        for M in range(16):
            A=list(pieces(L,M))
            assert len(set(A))==len(A)
            assert all(min(w)>=0 and sum(w)==2*L+4*M for w in A)
            assert sum(dim(w) for w in A)==comb(9+L,L)*comb(4+M,M)
        if L in (0,1,5,10,15):
            print("L",L,"M",M,"types",len(A),"dimension",sum(dim(w) for w in A))
    for v in range(1,26):
        a=8*v+9
        L,M=4*v-2,4*v
        g=(6*v+5,)*3+(5*v+5,v+6)
        assert tuple(j-6 for j in g) in pieces(L,M)
        assert g[0]<=a-1 and sum(g)==3*a-1
        assert 11+L+M==a and 13+2*M-5==a-1
        assert g[-1]>0 and a-1-g[0]>0
    print("boundary family v=1..25, skew decomposition dimensions L,M=0..15")
