"""Test the strict construction at both ends of intervals for floor(sqrt(a)/10)."""
from math import isqrt
from random import Random

def build(a,nu,bits):
    t=isqrt(a)//10
    H=a//100
    assert a>=10**6 and t>=100 and 2<=nu[0]<=t and len(nu)<=t
    d=list(range(t+1,t+len(nu)+1))
    for i in range(t):
        u=4*t+4*i
        d.extend((u+1,u+2) if bits>>i&1 else (u,u+3))
    assert sum(d)<=14*t*t
    q,r=divmod(a-2-sum(d),3*t)
    assert 3*t<=q<=35*t and r<=q
    d+=[3*t]*(q-r)+[3*t+1]*r
    assert sum(d)==a-2 and len(d)<=38*t<=H and max(d)<=8*t<=H
    # Read the bits directly from the output profile.
    labels=set(d)
    assert sum((4*t+4*i+1 in labels)<<i for i in range(t))==bits
    first=a-len(d)
    assert first>t
    tail=[2]
    for j,w in enumerate(nu):
        if j:tail.append(0)
        assert j==0 or tail[j-1]>=w
        assert d[j]==t+j+1 and d[j]<2*t+1
        new=w-tail[j]
        assert 0<=new<=d[j]+1
        first+=d[j]+1-new
        tail[j]=w
    first+=sum(v+1 for v in d[len(nu):])
    assert first==2*a-sum(nu)
    assert a*(a+1)-2*a>=first>=nu[0]
    if all(v%2==0 for v in nu):
        assert first%2==0 and (2*a+first)//2<=2*a
    return len(d),max(d)

if __name__=='__main__':
    rng=Random(777201)
    print('t a checks max-sites max-excess')
    for t in (100,101,144,500,1000):
        for a in (100*t*t,100*(t+1)**2-1):
            tests=[]
            for nu in ([2],[t]*t,[2]*(t-1)+[1],[t,1],list(range(t,0,-1))):
                for bits in [0,2**t-1]+[rng.getrandbits(t) for _ in range(7)]:
                    tests.append(build(a,nu,bits))
            print(t,a,len(tests),*(max(x) for x in zip(*tests)))
