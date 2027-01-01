"""Check the finite endpoint for the dense range at B+2q=2a+4."""
from itertools import combinations_with_replacement
from pathlib import Path
from sys import path
path.insert(0,str(Path(__file__).resolve().parents[1]/'linear-output'))
from characters import pleth

assert __debug__
a,b,B=11,12,16
count=S=T=0
for y in combinations_with_replacement(range(1,6),3):
    nu=(5,)+y[::-1]
    lam=(a*b-B-sum(nu),B)+nu
    u,v=pleth(a,b,lam,0),pleth(b,a,lam,0)
    assert u<=v,(nu,u,v)
    count+=1
    S+=u
    T+=v
print(a,b,count,S,T)
