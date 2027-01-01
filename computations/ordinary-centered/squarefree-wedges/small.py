"""Auxiliary adjacent comparisons at x=1,2."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'marked-restriction'))
from boundary import centered,pleth

assert __debug__

def compute(q):
    a=q+2
    b=a+1
    B=a+2
    count=Counter()
    for size in range(q-1):
        for sub in combinations_with_replacement(range(1,q+1),size):
            nu=(q,)+sub[::-1]
            rho=(B,)+nu
            A=a*b-sum(rho)
            assert A-B>=a-1
            S=centered(a,0,rho)-centered(a-1,0,nu)
            T=centered(b,0,rho)-centered(a,0,nu)-centered(a,1,nu)
            assert T>=S>=0,(a,b,rho,S,T)
            J=centered(a-1,1,nu)
            assert S>=J
            if q<=4 or size==0:
                assert S==pleth(a,b,(A,)+rho,0)
                assert T==pleth(b,a,(A,)+rho,0)
                assert S-J==pleth(a,a,(A-a,)+rho,0)
                count['direct']+=1
            count['labels']+=1
            count['equal']+=int(T==S)
            count['sum T-S']+=T-S
            count['sum JS']+=J
    print(q,a,b,dict(count),flush=True)

def direct_two(q):
    a=q+3
    b=a+1
    B=b+2
    count=Counter()
    for size in range(q):
        for sub in combinations_with_replacement(range(1,q+1),size):
            nu=(q,)+sub[::-1]
            rho=(B,)+nu
            A=a*b-sum(rho)
            assert A-B>=a-1 and len(nu)<=q
            S=pleth(a,b,(A,)+rho,0)
            T=pleth(b,a,(A,)+rho,0)
            assert S-centered(a-1,2,nu)==pleth(a,a,(A-a,)+rho,0)
            assert T>=S>=0
            count['labels']+=1
            count['equal']+=int(T==S)
            count['sum T-S']+=T-S
    print('x=2',q,a,b,dict(count),flush=True)

if __name__=='__main__':
    for q in range(3,8):
        compute(q)
        pleth.cache_clear()
        centered.cache_clear()
    for q in (3,4):
        direct_two(q)
        pleth.cache_clear()
