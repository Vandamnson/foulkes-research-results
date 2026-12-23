"""Compute ordinary multiplicities and both sectors of the refined lower bound."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'binary-triples'))
from bounds import M,degree,G
sys.path.insert(0,str(base/'binary-incidence'))
from two_sites import actual
assert __debug__


def value(poly,i):
    if isinstance(poly,dict):
        return poly.get(i,0)
    return poly[i] if 0<=i<len(poly) else 0


def sums(a,b,m,v,weight,K):
    pos = neg = other = 0
    for t in range(K):
        for D in combinations(range(1,K),t):
            r = v-t+1
            w = weight-sum(D)
            if r>=1:
                other += value(M(a,b,m+t,r,K),w)
            else:
                g = value(G(K-1,b-m-t),w)-value(G(K-1,a-m-t),w)
                if r%2:
                    neg += g
                else:
                    pos += g
    assert pos>=neg and other>=0
    assert pos-neg+other==value(M(a,b,m,v+1),weight)
    return pos,neg,other


def main():
    ntests = negative = 0
    for K in range(2,9):
        for v in range(1,K+1):
            for a in (9,10,12):
                for b in (a+1,a+4):
                    for m in (8,9,11):
                        for w in range(25):
                            x,y,z = sums(a,b,m,v,w,K)
                            negative += bool(y)
                            ntests += 1
    print("layer comparisons",ntests,"with a negative term",negative)
    L = 12
    nu = (5,)+(4,)*9
    rho = (4,)*11
    K = 5
    assert degree(L,rho)==1 and degree(L-1,rho)==0
    print("a b B S T difference positive negative other bound")
    cases = 0
    for a,b in ((14,15),(14,17),(15,16)):
        for B in (8,9,10,12):
            assert 2*B<=L*(L-2*K)
            S,T = (actual(n,c,(B,)+nu)[-1] for n,c in ((a,b),(b,a)))
            pos = neg = other = 0
            for m in range(L,b+1):
                mult = degree(m,rho)-degree(m-1,rho)
                assert mult>=0
                x,y,z = sums(a,b,m,1,B-3,K)
                if (a,b,B,m)==(14,15,9,12):
                    assert (x,y,z)==(4,1,0)
                pos += x*mult
                neg += y*mult
                other += z*mult
            bound = pos-neg+other
            assert 0<=bound<=T-S
            print(a,b,B,S,T,T-S,pos,neg,other,bound,flush=True)
            cases += 1
    print("ordinary comparisons",cases)


if __name__=="__main__":
    main()
