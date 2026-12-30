"""Exact extraction of the two rank-two identities and the first profile."""
import sys
from pathlib import Path
from math import comb
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'simplex-cubic'))
from generators import Poly,variables
from itertools import permutations

u,v,t,y=range(4)
A0=variables(8)
A,B=A0[:4],A0[4:]
ids={(i,j):k for k,(i,j) in enumerate((i,j) for i in range(4) for j in range(i,4))}
S0=variables(10)
def S(i,j): return S0[ids[tuple(sorted((i,j)))]]
raw=[A[i]*B[j]+B[i]*A[j] for i,j in ids]
def D(x,z):
    ans=Poly(0)
    I=(u,v,x)
    J=(u,v,z)
    for p in permutations(range(3)):
        c=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        for i,j in enumerate(p): c*=S(I[i],J[j])
        ans+=c
    return ans
a,b,U,V,T,Y=S(u,v),S(t,y),S(u,u),S(v,v),S(t,t),S(y,y)
p2=S(u,t)*S(v,y)-S(u,y)*S(v,t)+a*b
F=4*a*p2**2-2*U*V*b*p2-a*U*V*T*Y
C=4*a*b*D(t,y)+2*a*Y*D(t,t)
goal=16*((A[u]*B[v])**3*(A[y]*B[t])**2+(A[v]*B[u])**3*(A[t]*B[y])**2)
assert not ((F+C).sub(raw)-goal)
q=(F+C).diff(ids[(u,v)]).sub(raw)
r={k:v for k,v in q.items() if all(j in k for j in [u,v,u+4,v+4])}
print("specialized derivative terms",len(q),"forbidden mixed terms",len(r))
assert not r


print("rank-two polynomial identity checked")
assert comb(6,3)*(-1)**3 == -20
for rank in range(1,9):
    n = rank+2
    N = comb(n+1,2)
    K = 6*(n+1)
    internal = 6*(N-2)+6
    h = internal-K+6
    assert h == 6*(N-n-1)
    order = K+2*h
    twos = 6*comb(rank+1,2)
    ones = 12*rank+2*rank*h
    assert rank*order == ones+2*twos
    if rank == 1:
        assert (K,internal,h,order,twos,ones) == (24,30,12,48,6,36)
    print("rank",rank,"order",order,"twos",twos,"ones",ones)
