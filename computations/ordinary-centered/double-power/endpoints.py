"""Direct Schur recurrence for finite endpoints at B+q=2a+2."""
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'linear-output'))
from characters import pleth

assert __debug__


def test(K,q):
    a=K+q-1
    b=a+1
    B=b+K
    assert B+q==2*a+2
    S=T=0
    record=[]
    for l in range(1,a-1):
        for lower in combinations_with_replacement(range(1,q+1),l-1):
            nu=(q,)+lower[::-1]
            lam=(a*b-B-sum(nu),B)+nu
            assert lam[0]>=B
            x,y=pleth(a,b,lam,0),pleth(b,a,lam,0)
            assert x<=y,(K,q,nu,x,y)
            S+=x
            T+=y
            record.append((y-x,nu))
    assert len(record)==comb(q+a-3,a-3)
    print(K,q,a,len(record),S,T,min(record),flush=True)


if __name__=='__main__':
    for K,q in [(2,3),(2,4),(3,3),(3,4),(3,5),(4,3)]:
        test(K,q)
        pleth.cache_clear()
