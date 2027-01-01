"""The finite boundary B+q=2a+1 from centered cycle characters."""
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'marked-restriction'))
from boundary import centered,pleth

assert __debug__


def unrestricted(n,rows):
    return centered(n,0,rows)


def count(n,c,B,nu):
    assert 2*B+sum(nu)<=n*c
    assert B+nu[0]<=2*c+1
    loss=sum(centered(n-1,j,nu) for j in range(B-c))
    return unrestricted(n,(B,)+nu)-loss


def check(K,q):
    a=K+q
    b=a+1
    B=b+K
    assert B+q==2*a+1
    labels=S=T=direct=0
    gaps=[]
    for l in range(1,a-1):
        for rest in combinations_with_replacement(range(1,q+1),l-1):
            nu=(q,)+rest[::-1]
            x,y=count(a,b,B,nu),count(b,a,B,nu)
            assert y>=x>=0,(K,q,nu,x,y)
            S+=x
            T+=y
            labels+=1
            gaps.append((y-x,nu))
            if a<=7:
                lam=(a*b-B-sum(nu),B)+nu
                assert x==pleth(a,b,lam,0) and y==pleth(b,a,lam,0)
                direct+=1
    assert labels==comb(q+a-3,a-3)
    print(K,q,a,labels,S,T,direct,min(gaps),flush=True)


if __name__=='__main__':
    for K in range(2,5):
        for q in range(2,K+2):
            check(K,q)
            pleth.cache_clear()
