"""Small fourth-width labels left by the two propositions in Exchange.md."""
from itertools import combinations_with_replacement
from pathlib import Path
from sys import path
path.insert(0,str(Path(__file__).resolve().parents[1]/'linear-output'))
from characters import pleth

assert __debug__
for s in range(4,13):
    a,b,B=s+1,s+2,2*s-2
    count=S=T=0
    for l in range(1,min(s-2,3 if s>=9 else s)+1):
        for y in combinations_with_replacement(range(1,5),l-1):
            nu=(4,)+y[::-1]; p=sum(nu)
            if 2*s>p+3*l+3 and p+2*(s-4)<=s*(s-3)+2: continue
            if 2*l>=s+1+(nu[1] if l>1 else 0): continue
            lam=(a*b-B-p,B)+nu
            assert lam[0]>=B
            u,v=pleth(a,b,lam,0),pleth(b,a,lam,0)
            assert u<=v,(s,nu,u,v)
            count+=1
            S+=u
            T+=v
    print(a,b,count,S,T,flush=True)
    pleth.cache_clear()
