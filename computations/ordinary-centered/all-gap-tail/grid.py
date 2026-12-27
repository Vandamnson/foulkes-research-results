"""Deletion records, inversion and the weighted partition estimate."""
from collections import Counter
from decimal import Decimal as D, localcontext, ROUND_CEILING
from itertools import combinations_with_replacement
from math import isqrt
from random import Random

assert __debug__
R=Random(262704)
BASE=2**24


def block(k,H,a,base=BASE):
    if 4096*H*H<=a:
        return base
    with localcontext() as ctx:
        ctx.prec=60
        y=2**15*H*D(k+1).ln()/k
        assert abs(y-y.to_integral_value())>D('1e-32')
        return base+int(y.to_integral_value(rounding=ROUND_CEILING))


def compress(a,H,old,base=BASE):
    start=9*a//10
    previous=start
    excess=max(0,max(old,default=0)-a)
    far=sum(n for t,n in old.items() if t>start)
    counts={}
    new=Counter()
    moved=0
    final=None
    for v,n in sorted(old.items()):
        if v<=start:
            new[v]=n
            continue
        empty=v-previous-1
        b=block(far,H,a,base)
        num=min(empty//b,(excess+b-1)//b)
        if num:
            counts[far]=num
            final=far
        moved+=num*b
        excess=max(0,excess-num*b)
        previous=v
        far-=n
        assert v-moved>start
        new[v-moved]+=n
    assert not excess and max(new,default=0)<=a and len(new)==len(old)
    return new,counts,final


def invert(a,H,new,counts,base=BASE):
    start=9*a//10
    far=sum(n for t,n in new.items() if t>start)
    old=Counter()
    moved=cost=0
    for v,n in sorted(new.items()):
        if v>start:
            jump=counts.get(far,0)*block(far,H,a,base)
            cost+=far*jump
            moved+=jump
            far-=n
        old[v+moved]+=n
    return old,cost


def weight(profile):
    return sum(x*n for x,n in profile.items())


def exhaustive():
    # Reduced block size for exhaustive tests of the combinatorial rule.
    a=160
    counts=Counter()
    seen=set()
    for r in range(1,5):
        for raw in combinations_with_replacement(range(9*a//10+1,a+13),r):
            old=Counter(raw)
            new,record,last=compress(a,0,old,3)
            recovered,cost=invert(a,0,new,record,3)
            assert recovered==old and weight(old)-weight(new)==cost
            key=(tuple(sorted(new.items())),tuple(sorted(record.items())))
            assert key not in seen
            seen.add(key)
            counts[len(record)]+=1
    print('toy inverses by number of used boundaries',dict(sorted(counts.items())))


def main():
    exhaustive()
    examples=multi=over=weighted=0
    for b in (44,52,66,90):
        a=2**b
        for H in (2,isqrt(a)//64,a//(2**20*b*b)):
            if H<2:
                continue
            assert 4096*H*H<=a or 2**20*b*b*H<=a
            for _ in range(60):
                count=R.randint(2,34)
                p=a//2**30
                m=R.randint(1,p//(count+2))
                g=R.randint(1,p*a//(16*m*count))
                # Ensure strict upper levels, repeated groups and a cap violation.
                old=Counter({a//2:1,a+g:m})
                for i in range(count):
                    old[R.randrange(9*a//10+1,a+g)]+=R.randint(1,m)
                assert sum(old.values())<=p
                new,record,k=compress(a,H,old)
                recovered,delta=invert(a,H,new,record)
                assert k is not None and recovered==old
                assert delta==weight(old)-weight(new)
                n=block(k,H,a)
                F=sum(b for v,b in old.items() if v>9*a//10)
                assert delta-k*n<g*F and 16*k*n<=a
                examples+=1
                multi+=len(record)>1
                weighted+=n>BASE
                over+=max(new)<a
    assert weighted and multi and over
    print('actual block tests',examples,'multiple boundaries',multi,
          'last block overshoot',over,'logarithmic block',weighted)
    # Cumulative partitions versus the exponential estimate in Section 7.
    N=1200
    ways=[1]+[0]*N
    for k in range(1,N+1):
        for j in range(k,N+1):
            ways[j]+=ways[j-k]
    s=0
    for u,c in enumerate(ways):
        s+=c
        assert D(s).ln()<=3*D(u).sqrt()
    print('partition counts through',N,'cumulative',s)


if __name__=='__main__':
    main()
