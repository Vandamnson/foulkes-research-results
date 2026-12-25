"""Control the signed change of first weights when resolving marks into hits."""
from fractions import Fraction as Q
from math import factorial
from collections import Counter
from itertools import product
assert __debug__


def multiply(f,g):
    n=len(f)
    return [sum(f[i]*g[k-i] for i in range(k+1)) for k in range(n)]


def poisson(p,r=9):
    return [p**j/factorial(j) for j in range(r)]


def make(values,sign,p):
    old=poisson(p+sum(values))
    new=poisson(p)
    for i,t in enumerate(values):
        power=[t**j if j<=1 or i==0 and sign==1 else Q(0) for j in range(len(new))]
        new=multiply(new,power)
    assert old[:2]==new[:2]
    err=sum(abs(x-y) for x,y in zip(new,old))/sum(old)
    assert err<=4*sum(t*t for t in values)
    return old,new


def test(cnt):
    for k,l,h in product(range(1,6),repeat=3):
        u,v,b=Q(k,100),Q(l,100),Q(h,100)
        pos=make([u,v],1,Q(3,10))
        neg=make([b],-1,Q(1,5))
        for F in range(-3,6):
            def get(g,t):
                return sum(x*y for i,x in enumerate(g) for j,y in enumerate(t) if i-j<=F)
            prev=get(pos[0],neg[0])
            now=get(pos[1],neg[1])
            assert abs(now-prev)<=(u*u+v*v+b*b)*4*sum(pos[0])*sum(neg[0])
            cnt["finite projected caps"]+=1
            cnt["nontrivial change"]+=now!=prev
            for power in (1,2):
                # Shrink c by one and retain a new bit on by default.
                z=Q(4,7)
                c=2
                for I in (0,1):
                    w0=z**power*(-1)**((power-1)*(c+I))
                    w1=(z*b)**power*(1/b)**power*(-1)**((power-1)*(c-1+I+1))
                    w2=(z*b)**power*(-1)**((power-1)*(c-1+I))
                    assert w0==w1
                    assert w2==w0*b**power*(-1)**(power-1)
                    assert F-I==F+1-I-1
                    cnt["base and toggle identities"]+=1
    # Actual integer margins at corrected thresholds in a finite surrogate.
    for H in (201,407,813,1629):
        for shift in range(19):
            a=H*120
            vals=[H+j*7-51+shift for j in range(14)]
            lists=[[Q(a*v,a+sign*v) for v in vals] for sign in (1,-1,-1)]
            f=[j for row in lists for j in row]
            U=max(range(H-H//100,H+H//100+1),key=lambda h:min(abs(h-j) for j in f))
            r=min(abs(U-j) for j in f)
            assert r>0
            for s,L in zip((1,-1,-1),lists):
                for v,j in zip(vals,L):
                    assert (v>Q(a*U,a-s*U))==(j>U)
                    cnt["reclassified sizes"]+=(j>U)!=(v>U)
                    cnt["corrected tests"]+=1


if __name__=="__main__":
    cnt=Counter()
    test(cnt)
    for k,v in sorted(cnt.items()):
        print(k,v)
        assert v>0
