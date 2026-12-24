"""Average short scalar progressions over all later exponents in a truncated simplex."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"power-interval"))
from curvature import check
from prices import lattice
assert __debug__


def gram(beta,bits,L):
    t=len(beta)
    d=2+t+len(bits)
    axes=[Q(1,2**z) for z in beta]
    units=[(1,)+(0,)*(t-1)]
    for i in range(t):
        units.append(tuple(x+(j==i) for j,x in enumerate(units[0])))
    prob=[Q(1,1+2**abs(h)) for h in bits]
    signed=[p*(-1 if h>0 else 1) for p,h in zip(prob,bits)]
    # Clear common denominators for the exponent weights and for the bit means.
    den=2**(max(beta)*(L+2)+4)
    rem=prod(1-x for x in axes)
    raw=[ [0]*(t+2) for i in range(t+2)]
    mass=0
    agreement=0
    for v in lattice(t,L):
        energy=sum(x*y for x,y in zip(v,beta))
        w=Q(1,2**energy)*rem
        mass+=w
        if not any(x and y>=8 for x,y in zip(v,beta)):
            agreement+=w
        for shift in units:
            vec=tuple(x+y for x,y in zip(v,shift))
            exp=energy+sum(x*y for x,y in zip(shift,beta))
            for j in (2,3,4):
                a=(1,j,*vec)
                coeff=den>>(exp+j)
                assert coeff>0
                for i,x in enumerate(a):
                    for k,y in enumerate(a):
                        raw[i][k]+=x*y*coeff
    assert mass>=1-sum(x/(1-x) for x in axes)/(L+1)
    agreement*=prod(1-p for p,b in zip(prob,bits) if abs(b)>=8)
    assert agreement>Q(1,2)
    mat=[[Q(0) for i in range(d)] for j in range(d)]
    offset=2+t
    # Exact average over independent subset bits, in changed count coordinates.
    for i in range(offset):
        for j in range(offset):
            mat[i][j]=rem*raw[i][j]/den
        for j,p in enumerate(signed,offset):
            mat[i][j]=mat[j][i]=mat[i][0]*p
    for i,p in enumerate(signed,offset):
        for j,q in enumerate(signed,offset):
            mat[i][j]=mat[0][0]*(abs(p) if i==j else p*q)
    lower=[1,1]+axes+prob
    check(mat,[axes[0]*p/(10**4*d**2) for p in lower])
    return d


if __name__=="__main__":
    for beta in ((1,),(1,2,3),(2,4,7,9,13),(1,2,2,3,8,10,11)):
        dims=[]
        for m in (0,3,11,31):
            bits=tuple((-1)**j*(j%14) for j in range(m))
            dims.append(gram(beta,bits,7))
        print("later axes",len(beta),"strict matrix bounds in dimensions",dims)
    for t in (64,256,1024):
        # All later geometric ratios 1/2, singleton subset weight A=2^-t.
        # Y=2^t. Total-degree frequencies are negative binomial.
        f=Q(1,2**t)
        mass=f
        for j in range(3*t):
            f*=Q(t+j,2*(j+1))
            mass+=f
        assert mass>Q(999,1000)
        print("axes",t,"zero vector weight fraction 2^-"+str(t),
              "fraction below or at 3t > 999/1000")
