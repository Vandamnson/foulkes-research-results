"""Numerical inequalities and the finite test, exact rational arithmetic."""
from math import comb
from fractions import Fraction as F
from functools import cache
from random import Random
assert __debug__


def parameters(a,h,m0,prefix):
    """prefix(r) = sum of the first r parts of the tail, padded by zeros."""
    def last(test):
        lo,hi=0,h
        assert test(lo) and not test(hi)
        while lo+1<hi:
            r=(lo+hi)//2
            if test(r):
                lo=r
            else:
                hi=r
        return lo
    c=a//4
    P=last(lambda t: t*(c+1)<=prefix(t))
    U=last(lambda t: m0+t*(4*a//5+1)<=prefix(t+1))
    assert U<P and prefix(h)+prefix(1)<=a*c
    return P,U


def receivers(a,delta):
    return 1+(5*delta+a)//(2*a)


def levels(a,s):
    return ((a//(16*s)-1)//2)//5


@cache
def group_cost(a,g,J,missing,l,policy):
    z=g+missing
    if policy==1:
        s=(z-1)//3
    else:
        s=min((z-1)//3,g+J.bit_length())
    assert s>=0 and z>=l+2*s
    if not s:
        return F(1)
    N=levels(a,s)
    K=J-missing+2
    assert 180*N*s>=a and N>=1
    if policy==1:
        assert 5*s*(K+s)<=(g+J)**2
        assert 4*(K+s)<=N
    else:
        assert 8*(K+s)<=N
    return F(5*comb(s+K,s),comb(N+s-1,s))


def certificate(a,G,J,P,U,policy):
    assert 64*P<=a and 1<=P and 0<=U<P
    if policy==1:
        assert 144*(G+J)**2<=a
    else:
        assert 1440*(G+J+2)*(G+J.bit_length())<=a
    ans=F(0)
    # P-1 may be used as a common upper estimate of U for every increment.
    for g in range(1,G+1):
        H=a+g-4*a//5
        holes=F(comb(H,g),comb(H-U,g))
        assert holes<=F(64,59)**g
        L=receivers(a,g*U)
        assert L<=g and 64*L<=a
        cost=max(F(P*(4 if l==1 else 16),a)**l*
                 sum(group_cost(a,g,J,j,l,policy) for j in range(J+1))
                 for l in range(1,L+1))
        ans=max(ans,cost*holes)
    assert ans<F(5,6)
    return ans


def sweep():
    Q=F(64,59)**3
    first=3*Q/16*(1+5*Q/(4-Q))
    second=3*Q/16*(1+5*Q/(8-Q))+F(5,16)*F(8,59)
    assert max(first,second)<F(5,6)
    print('global loads',first,second)
    test=0
    for a in range(144,20001):
        P=a//64
        if a<400:
            assert a//2-2-P-2*P-1>=F(a,4)
        else:
            assert 3*F(a,10)-2-2*P-1>=F(a,4)
            assert a//10-2*P-1>=F(a,16)
            assert a//5+a//64+2<=a//4
        for s in range(1,1+a//1584):
            N=levels(a,s)
            assert N==(a-16*s)//(160*s) and 180*N*s>=a
            test+=1
    print('level and interval floors',test,'a from 144 to 20000')
    samples=0
    worst=F()
    for policy in (1,2):
        for G in range(1,22):
            for J in list(range(16))+[31,54,73]:
                a=(144*(G+J)**2 if policy==1 else
                   1440*(G+J+2)*(G+J.bit_length()))
                P=a//64
                worst=max(worst,certificate(a,G,J,P,P-1,policy))
                samples+=1
    print('boundary certificates',samples,'maximum load',worst)
    rng=Random(4067)
    samples=0
    for _ in range(50000):
        a=rng.randrange(400,10**10)
        j=rng.randint(a-a//64,a)
        B=rng.randint(0,a//16)
        delta=rng.randrange(0,a*a//170)
        l=receivers(a,delta)
        assert 64*l<=a
        N=j+l-B+delta
        assert 20*N>=7*a*(l+1) and 50*N<=31*a*(l+1)
        samples+=1
    print('mean bounds',samples)


def families():
    for n in [1,2,7,20,41,10**4,10**9]:
        a,v=2304*n*n,4*n*n
        b,h=a+2*n,a-2*n
        m=v+v*(b-v)
        prefix=lambda t: 0 if t==0 else m+v*(min(t,h-1)-1)
        d=prefix(h)
        assert m>b and a*b-d>=m and 2*v<=h-1
        assert 144*(b-h)**2==a and 256*d<=a*a
        P,U=parameters(a,h,b,prefix)
        assert 64*P<=a
        print('strict n',n,'a',a,'G J',b-a,a-h,'P U',P,U,'simultaneous',v)
        if n<=7:
            # Use the weaker common bound U <= P-1.
            print(' finite load <=',F((certificate(a,b-a,a-h,P,P-1,1)*10000).__ceil__(),10000))
    a=10**8
    G,J=1,3200
    assert 144*(G+J)**2>a
    ans=certificate(a,G,J,a//64,a//64-1,2)
    print('height variant a G J',a,G,J,'load <',F(int(10000*ans)+1,10000))


if __name__=='__main__':
    sweep()
    families()
