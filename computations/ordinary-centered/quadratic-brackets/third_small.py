"""Finite checks for the third transverse width at B=2a-2."""
from itertools import combinations_with_replacement
from pathlib import Path
from sys import path
path.insert(0,str(Path(__file__).resolve().parents[1]/'linear-output'))
from characters import pleth

assert __debug__
for a in range(4,13):
    b,B=a+1,2*a-2
    count=S=T=0
    for l in range(1,a-1):
        for y in combinations_with_replacement(range(1,4),l-1):
            nu=(3,)+y[::-1]; p=sum(nu)
            if 2*l>=a+1+(nu[1] if l>1 else 0): continue
            if a>=10 and nu[1:]!=(3,)+(2,)*(l-2):continue
            lam=(a*b-B-p,B)+nu
            assert lam[0]>=B
            u,v=pleth(a,b,lam,0),pleth(b,a,lam,0)
            assert u<=v,(a,nu,u,v)
            count+=1
            S+=u
            T+=v
    print(a,b,count,S,T,flush=True)
    pleth.cache_clear()
