"""Repeated occurrences in the complement identity, with integral switching factors."""
from orders import order,comb,factorial
from functools import cache
from collections import Counter


def falling(d,e):
    return factorial(d)//factorial(d-e)


def profiles(s,lo=(2,1)):
    if not s:
        yield ()
        return
    for d in (2,3):
        for r in range(1,min(s,d)+1):
            if (d,r)<lo:continue
            for other in profiles(s-r,(d,r)):yield ((d,r),)+other


def coefficients(profile):
    z=[1]
    for d,r in profile:
        v=[1]
        for e in range(r):
            x,y=-v[-1]*(d-e),d-r+1+e
            # The product has been scaled by the common denominator (d)_r.
            if e==0:
                x*=falling(d,r)
                v[0]*=falling(d,r)
            assert x%y==0
            v.append(x//y)
        for e,w in enumerate(v):
            assert w==(-1)**e*falling(d,e)*falling(d,r-e)
        t=[0]*(len(z)+r)
        for i,w in enumerate(z):
            for e,x in enumerate(v):t[i+e]+=w*comb(r,e)*x
        z=t
    return z


@cache
def weights(s,c,k):
    return tuple(order(3*s,2*c-s,s+c,s+e,k) for e in range(s+1))


def check(s):
    counts=Counter()
    repeated=0
    for profile in profiles(s):
        c=sum(d for d,r in profile)
        z=coefficients(profile)
        assert z[0] and z==[(-1)**s*w for w in z[::-1]]
        live=[]
        for k in range(s+1):
            val=sum(x*y for x,y in zip(z,weights(s,c,k)))
            if val:live.append(k)
        assert live and all((s-k)%2==0 for k in live)
        repeated+=any(r>1 for d,r in profile)
        counts[live[0]]+=1
    print('s',s,'profiles',sum(counts.values()),'repeated',repeated,'first orders',sorted(counts))


if __name__=='__main__':
    for s in range(1,25):check(s)
