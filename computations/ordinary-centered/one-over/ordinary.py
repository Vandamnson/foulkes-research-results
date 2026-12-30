"""Ordinary plethysm via symmetric-power Newton sums and alternation."""
from itertools import permutations
from functools import cache


@cache
def compositions(d,n):
    if n==1:
        return ((d,),)
    return tuple((i,)+v for i in range(d+1) for v in compositions(d-i,n-1))


@cache
def weight(a,b,v):
    assert a*b==sum(v)
    if a<=1:
        return 1
    value = 0
    for step in range(1,a+1):
        for t in compositions(b,len(v)):
            if any(step*x>y for x,y in zip(t,v)):
                continue
            new = tuple(sorted((y-step*x for x,y in zip(t,v)),reverse=True))
            value += weight(a-step,b,new)
    assert value%a==0
    return value//a


def test(a):
    b = a+1
    shifts = []
    for p in permutations(range(a)):
        sign = (-1)**sum(v>u for i,v in enumerate(p) for u in p[i+1:])
        shifts.append((tuple(v-i for i,v in enumerate(p)),sign))
    def multiplicity(n,d,lam):
        s = 0
        for u,sign in shifts:
            y = tuple(v+w for v,w in zip(lam,u))
            if min(y)>=0:
                s += sign*weight(n,d,tuple(sorted(y,reverse=True)))
        return s

    def tails(n,cap):
        if not n:
            yield ()
        else:
            for j in range(1,cap+1):
                for t in tails(n-1,j):
                    yield (j,)+t
    full = pos = 0
    data = []
    for t in tails(a-2,b):
        q = b+1
        m = a*b-q-sum(t)
        if m<q:
            continue
        lam = (m,q)+t
        S = multiplicity(a,b,lam)
        T = multiplicity(b,a,lam)
        assert T>=S>=0
        full += 1
        pos += int(S>0)
        if a>=4 and lam[-1]==1 and m-q in [a-2,a-1]:
            data.append((m-q,S,T))
    print('a',a,'full',full,'positive sources',pos,'boundary',sorted(data))


for a in range(3,7):
    test(a)
