"""Finite decoding and prefix checks for Schedules.md.

We use a finite set of geometric levels and deterministic time lists
to exercise both decoders. These lists are not samples for estimating
the probability of simultaneous feasibility in the asymptotic argument.
"""
from fractions import Fraction as Q
from math import ceil
from bisect import bisect_right
from collections import Counter


T = 10000
C = 6
J = 9
ends = [Q(0)]+[Q(9,10)*Q(10,11)**i for i in range(J-1,-1,-1)]+[Q(1)]
prob = [b-a for a,b in zip(ends,ends[1:])]
stages = range(J+1)
assert sum(prob)==1


def cuts(n):
    # Stage counts for the equally spaced times (j+1/2)/n
    return [int(x*n+Q(1,2)) for x in ends]


def time_batch(n):
    # Use the first n distinct points of a binary radical inverse list.
    N = 1<<n.bit_length()
    bounds = cuts(N)
    i = 0
    for _ in range(n):
        yield bisect_right(bounds,i)-1
        k = N//2
        while k and i&k:
            i ^= k
            k //= 2
        i ^= k


def initial(n,xi,excess):
    # Order the available low indices by their original times.
    # Check advancing rather than delaying every nonexceptional tag.
    cut = cuts(n)
    c = [ceil(n*p*xi+C) for p in prob[:J]]
    c.append(n-len(excess)-sum(c))
    assert min(c)>0
    buckets = []
    j = 0
    for s in stages:
        bucket = []
        while len(bucket)<c[s]:
            assert j<n
            if j not in excess:
                assert s<=bisect_right(cut,j)-1
                bucket.append(j)
            j += 1
        buckets.append(bucket)
    return buckets


def small():
    d = 20*T
    t = d-2*T
    N = d-T
    buckets = initial(N,Q(100001,100000),{2,20})
    assert len(buckets[-1])>=Q(100001,100000)*t*prob[-1]+C
    count = Counter()
    decoder = {}
    for n,s in enumerate(time_batch(300000)):
        w = len(buckets[s])
        c,r = divmod(count[s],w)
        pos = T+buckets[s][r]
        assert T<=pos<d and pos-T not in (2,20)
        assert (c+1)*t<=d+n
        assert (pos,c+1) not in decoder
        decoder[pos,c+1] = d+n
        count[s] += 1
    print("Fixed interval prefix colors and unique indices",len(decoder))


def deficient():
    buckets = initial(T,Q(101,100),{9,T-5})
    assert J*(C+1)<=T//100
    assert len(buckets[-1])>Q(8*T,100)
    y = cuts(1000*T)
    total = 0
    for s in stages:
        n = y[s+1]-y[s]
        size = len(buckets[s])
        # The position in the pass and the color invert by Euclidean division.
        assert ceil(Q(n,size))<=4000
        for j in (0,min(n-1,size-1),min(n-1,size),n-1):
            c,r = divmod(j,size)
            pos = buckets[s][r]
            assert pos<T and pos not in (9,T-5)
            assert c*size+buckets[s].index(pos)==j
        total += n
    assert total==1000*T
    print("Deficient schedule aggregate capacity verified for",total,"indices")


def groups():
    R = 1164
    d = [Q(251,250)*p+Q(C,T) for p in prob]
    positions = [[] for _ in stages]
    curr = 4*T
    for X in range(1,R+1):
        for s in stages:
            required = ceil(d[s]*(X+T))
            while len(positions[s])<required:
                positions[s].append(curr)
                curr += 1
    r = 0
    decoder = {}
    while r<=301:
        b = 1+r//100
        count = Counter()
        for j,s in enumerate(time_batch(R*b)):
            x,i = divmod(j,b)
            n,c = divmod(count[s],b)
            pos = positions[s][n]
            assert 100*pos<=102*x+600*T
            assert 100*(r+c)<=101*(r+i)
            assert (pos,r+c) not in decoder
            decoder[pos,r+c] = (x,r+i)
            count[s] += 1
        r += b
    assert len(decoder)==R*r==len(set(decoder.values()))
    print("Geometric color groups and distinct recovered tags",len(decoder))


if __name__=="__main__":
    small()
    deficient()
    groups()
