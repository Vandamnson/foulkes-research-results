"""A nonzero relation surviving the symmetry and diagonal test at every odd a."""
from fractions import Fraction
from math import comb,factorial
from relations import *
from operators import parity

def full_slice(a):
    d=a-1
    P=tuple((d-i,i,0) for i in range(a))
    Q=tuple((d-1-i,i,0) for i in range(d))
    col=[]
    for ell in range(2):
        for j in range(d):
            t=(d-1-j,j,1)
            e=(int(ell==0),int(ell==1),0)
            K,R=residual(mark(e,P+(t,)))
            expected=Counter()
            for k in range(2):
                if not t[k]:continue
                b=(int(k==0),int(k==1),0)
                N=Q+(sub(t,b),)
                for i in range(a):
                    u=add(e,P[i]); w=add(b,P[d-i])
                    expected[u,w,tuple(sorted(N))]+=parity(N)*t[k]*factorial(d)*(-1)**i*comb(d,i)
            assert K==clean(expected)
            col.append(R)
    nullity=len(col)-rank(col)
    assert nullity==(d+1 if d%2==0 else 0)
    print("one z, a",a,"tested",len(col),"test nullity",nullity,flush=True)

def test(a):
    d=a-1
    x=(1,0,0)
    T=tuple((d-i,i,0) for i in range(a))+((d-1,0,1),)
    K,R=residual(mark(x,T))
    N=tuple((d-1-i,i,0) for i in range(d))+((d-2,0,1),)
    c=parity(N)*factorial(d)*(d-1)
    expected={((a-i,i,0),(i+1,d-i,0),tuple(sorted(N))):c*(-1)**i*comb(d,i) for i in range(a)}
    assert K==expected
    assert (not R)==(a%2==1)
    wt=add(x,weight(T))
    assert wt==(d*a//2+d,d*a//2,1)
    if a%2:
        p=lambda i:Fraction((-1)**i,a*comb(d,i))
        coef=1+sum(p(i)-p(0) for i in list(range(1,a))+[1])
        assert coef==Fraction(d-2,d*(d+2))
        print('a',a,'type',wt,'mixed terms',len(K),'test zero','reverse coefficient',coef,flush=True)
    else:
        print('a',a,'type',wt,'mixed terms',len(K),'antisymmetric',flush=True)
if __name__=='__main__':
    for a in range(3,12):
        test(a)
        if a>=4:full_slice(a)
