"""Exact checks of the cap, filtration, propagation and corollary bounds."""
from collections import Counter
from functools import cache
from math import comb,isqrt
from fractions import Fraction as F

assert __debug__

@cache
def parameters(D,q):
    R=isqrt(q-1)+1
    L=(R-1).bit_length()
    M=((D+1)*comb(R+2*D,D)-1).bit_length()
    H=q+D*R+(R+D)*(2*D+M+L+1)+M*(2*R+M)+(L+1)*R
    return R,L,M,H

def verify(D,q,K,counts):
    H=parameters(D,q)[-1]
    assert D>=2 and q>=2*D and K>=max(H+2,90*D)
    a=K+q-D+1
    B=K+a+1
    p=(a-2)*q
    assert 2*B+p<=a*a
    for h in range(D):
        i=a+1+h
        x=K-h
        d=D-h
        assert x+q==a+d-1 and 2*B+p<=(i-1)*a+1
        if d<=1:continue
        H2=parameters(d,q)[-1]
        assert H2<=H-h and x>=max(H2+2,90*d)
        N=x+q-d
        E=N-q
        P=2*x+2-d
        assert N==a-1 and B-h-q==P
        assert N>=x+d and 2*x+3<=(N+1)*2
        assert 2*(B-h)+p<=a*a
        assert 2*x-1<=N*2 and 2*x+1<=(N+1)*2
        # All scalar grades that might enter the quotient in (5).
        for u in range(d):
            t=x-u
            assert t-(u+E+1)==d-1-2*u
            assert P-t-(N+2-q-E)==u+E
            counts['upper scalar grades']+=1
        # Bound the support of simultaneous powers. Check all e in the
        # smaller cases, including e where the quotient vanishes.
        if h==0 and K<=1500:
            for e in range(1,E+1):
                assert e+x//max(3,e)<=E+1
                counts['support levels']+=1
        for e in (1,2,3,E):
            assert e+x//max(3,e)<=E+1
        counts['propagated parameter sets']+=1

def corollary(a,counts):
    # q and D are at their largest independent values in the corollary.
    q=2*a//5
    D=isqrt(a)//256
    assert D>=2 and q>=2*D
    R,L,M,H=parameters(D,q)
    assert (100*R)**2<=64**2*a
    assert (40*(L+1))**2<=a and (20*M)**2<=a
    assert 11**2*a>=(256*M)**2
    assert 20*(H-q)<=3*a
    assert 3*a>=5*max(H+2,90*D)
    counts['corollary endpoints']+=1

def run():
    s=Counter()
    for D in list(range(2,33))+[64,100]:
        for q in sorted({2*D,2*D+1,3*D,7*D,31*D,500,10000}):
            K=max(parameters(D,q)[-1]+2,90*D)
            for k in (K,2*K+7):
                verify(D,q,k,s)
    for D in list(range(2,200))+[256,500,1024,5000]:
        for a in ((256*D)**2,(256*D)**2+1,(256*(D+1))**2-1):
            corollary(a,s)
    dr,rr,ll,mm=F(1,256),F(64,100),F(1,40),F(1,20)
    ratio=dr*rr+(rr+dr)*(2*dr+mm+ll)+mm*(2*rr+mm)+ll*rr
    assert ratio<F(15,100)
    print(dict(s))
    print("coefficient upper bound for (H-q)/a",ratio,float(ratio))

if __name__=='__main__':run()
