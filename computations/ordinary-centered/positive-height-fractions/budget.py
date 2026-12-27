"""Integer stress checks on the reserves, site uses and pair intervals."""
from fractions import Fraction as Q
from random import Random

assert __debug__
rng=Random(70129)


def ceil_div(a,b):
    return -(-a//b)


def check(N,a,g,j,k,P,delta,t,s):
    i=a+g
    n=j-k
    z=i-j
    c=a//N**10
    u=a//N
    U=a//N**7
    assert N**40*P<=a and j>=ceil_div(200*a,N) and n>=ceil_div(200*a,N)-2
    assert 0<=delta<=g*P and delta<(P+1)*(c+1)
    assert 0<=t<=min(g//N**26,3*a//N**15)
    assert 0<=s<=min(z,a)//N
    if z<100:
        assert k<j+1+delta-2*u and j+1+delta-u<a
        assert u-delta>0
        return
    l=10+ceil_div(8*delta,U)
    assert (1-Q(8,N))*delta+ceil_div(8*a,N**9)*l<=2*u+delta<=2*u*l
    assert U+ceil_div(8*a,N**9)<=2*u<4*u-P
    assert 2*l+1<=23+Q(z,N)
    assert 2*l+1+t<=Q(a,N)
    assert 2*l+1+3*(s+t)<=z
    assert Q(a,N**11)+t<=c
    assert Q(a,N**9)>c and (2*a)//N**9-ceil_div(a,N**9)+1-2*P-1>=Q(a,2*N**9)
    for excess in (0,n-ceil_div(8*a,N)):
        total=j+2*l+1-2*u+t-excess
        assert total-2*u>=k+Q(4*a,N) and total-ceil_div(a,N)<a
        e=z-2*l-1-t-s
        assert total+e+s+excess==i-2*u
        assert e>=2*(s+t)
    assert Q(a,2*P*N**9)>=N**30
    # Verify (31) after weakening log N to 1.
    assert ((l+1)*30-300)*a>=(2*N**6+Q(3,N)+3*N**2)*delta


def varied(N,a):
    P=a//N**40
    c=a//N**10
    h=ceil_div(200*a,N)
    count=0
    for j in sorted({a,a-3,a-98,a-99,a//2,h}):
        for k in (0,j-h+2):
            for g in (1,2,98,99,100,N**50-1,N**50,a,a+1,P*c):
                bound=min(g*P,(P+1)*(c+1)-1)
                for delta in sorted({0,min(1,bound),bound,rng.randrange(bound+1)}):
                    t=min(g//N**26,3*a//N**15)
                    s=min(a+g-j,a)//N
                    check(N,a,g,j,k,P,delta,t,s)
                    count+=1
    print('N',N,'width bits',a.bit_length(),'integer budget tests',count)


def actual_packing(N):
    # One repeated high group, g deleted levels. Its charged cost can
    # require consecutive donors. Construct the actual packs arithmetically.
    a=N**61+N**24+17
    u=a//N
    U=a//N**7
    F=N**5
    R=ceil_div(F,N)
    peak=N**26*(F+R)
    oldpeak=N**26*F
    assert peak<=a//N**10
    for g in (a//N**15,a//N**12,5*a//N**12):
        delta=g*F
        s=(N-10)*g//(N*N**26)
        l=10+ceil_div(8*delta,U)
        nums=[U//peak]*(s//(U//peak))
        if s%(U//peak):
            nums.append(s%(U//peak))
        assert len(nums)<=l
        occupied=len(nums)
        nums.extend([0]*(l-len(nums)))
        ds=[peak*v+ceil_div(8*a,N**9) for v in nums]
        free=2*u+delta-sum(ds)
        assert free>=0
        for j in range(l):
            take=min(free,2*u-ds[j])
            ds[j]+=take
            free-=take
        assert not free
        seen={a}
        for j in range(l):
            degree=oldpeak if j%2 else peak-1
            cost=nums[j]*degree
            x=ceil_div(a,N**9)
            while x in seen or ds[j]-cost-x in seen:
                x+=1
            y=ds[j]-cost-x
            assert x<=2*a//N**9 and a//N**10<x<y<4*u
            assert x+y+cost==ds[j]
            seen.update((x,y))
        assert len(seen)==1+2*l
        print('full allocation for N',N,'small donors',l,'inserting',occupied,
              'recovered pairs',l)


if __name__=='__main__':
    for N in (4096,4129,10000,131071):
        for a in (N**40,N**41+29,N**50-1,N**50,N**53+1,N**80-3):
            varied(N,a)
    actual_packing(4096)
