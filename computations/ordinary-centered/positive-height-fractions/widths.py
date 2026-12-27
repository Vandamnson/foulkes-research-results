"""Full and partial removal with the unoccupied top included.
A small variant tests the decoding theorem exhaustively. Widths are
ordered as top, small, and ordinary groups.
"""
from collections import Counter
from itertools import product
from fractions import Fraction
from math import comb
from random import Random

assert __debug__


def inverse(d,N,bit):
    low=(N*d+N-2)//(N-1)
    old=low+bit
    assert old*(N-1)//N==d
    return old


def forward(initial,g,N,threshold):
    current=list(initial)
    flags=[[] for _ in initial]
    left=g
    while left>current[0]:
        elig=[j for j in range(1,len(current)) if current[j]>=threshold[j]]
        steps=[j for j in elig if (current[j]+N-1)//N<=left]
        if not steps:
            options=elig
            break
        j=min(steps)
        full=current[j]
        current[j]=full*(N-1)//N
        flags[j].append(full-inverse(current[j],N,0))
        assert flags[j][-1] in (0,1)
        left-=full-current[j]
    else:
        options=[0]
    record=tuple(tuple(reversed(row)) for row in flags)
    for last in options:
        end=current.copy()
        end[last]-=left
        assert min(end)>=0 and sum(initial)-sum(end)==g
        if last:
            assert 0<left<(current[last]+N-1)//N
        yield tuple(end),record,last,left


def restore_weak(d,N,flags,strict):
    for bit in flags:
        old=(N*d+N-2)//(N-1)+bit
        if strict and old*(N-1)//N!=d:
            return None
        d=old
    return d


def decode(end,g,N,record,last):
    # Determine the size using only the known gap and inverse bits.
    vals=[restore_weak(x,N,b,True) if j!=last else None
          for j,(x,b) in enumerate(zip(end,record))]
    target=sum(end)+g-sum(x for j,x in enumerate(vals) if j!=last)
    width=target
    for _ in record[last]:
        width=width*(N-1)//N
    lo=width-end[last]
    assert 0<=lo<=g and restore_weak(end[last]+lo,N,record[last],True)==target
    vals[last]=target
    return tuple(vals),lo


def small():
    counts=Counter()
    seen=set()
    N=4
    for initial in product(range(10),range(14),range(14)):
        for g in range(1,min(sum(initial),13)+1):
            for end,bits,last,v in forward(initial,g,N,[0,4,6]):
                key=end,bits,last,g
                assert key not in seen
                seen.add(key)
                assert decode(end,g,N,bits,last)==(initial,v)
                counts['top' if last==0 else 'partial']+=1
                counts['positive top and full']+=not last and bool(v) and any(bits)
                counts['partial after same full']+=bool(last and bits[last])
                counts['two possible widths']+=any(1 in b for b in bits)
                counts['zero remainder']+=v==0
    assert all(counts.values())
    print('toy distinct records',len(seen),dict(sorted(counts.items())))


def direct():
    # Reverse all distributions of removed levels in up to five gaps.
    checks=0
    for gaps in range(1,6):
        for widths in product(range(4),repeat=gaps):
            D=sum(widths)
            if not D:
                continue
            # Coefficients for all subsets in one restored gap.
            counts=[1]+[0]*10
            for w in widths:
                counts=[sum(counts[u-v]*comb(w+v,v) for v in range(u+1))
                        for u in range(11)]
            for u,ways in enumerate(counts):
                assert ways==comb(D+u+gaps-1,u)
                assert Fraction(ways,comb(D+u,u))<=Fraction(D+u,D)**(gaps-1)
                checks+=1
    print('inverse subset counts',checks)


def large():
    rng=Random(71126)
    batches=used=extra=0
    N=4096
    a=N**62
    # Full thresholds are used. Three actual regular intervals are enough.
    F=[N**5]
    for _ in range(2):
        F.append(F[-1]+(F[-1]+N-1)//N)
    for _ in range(18):
        g=rng.randint(a//5,2*a)
        total=a+g-4*(a//N)-(F[-1]+1)
        cuts=sorted([0,total]+[rng.randrange(total) for j in range(4)])
        if rng.randrange(2):
            cuts[1]=0
        start=tuple(y-x for x,y in zip(cuts,cuts[1:]))
        losses=[rng.randrange(a//10) for _ in F]
        thresholds=[0,a//N]
        for f,p in zip(F,losses):
            A=p+20*N**26*f+Fraction(20*N**12*a,N**26*f)
            Q=A*Fraction(N+80,N)
            thresholds.append(-(-Q.numerator//Q.denominator))
        credit=0
        for end,bits,last,v in forward(start,g,N,thresholds):
            assert decode(end,g,N,bits,last)==(start,v)
            credit+=a if not last else N*(end[last]+v)
            batches+=1
            used+=any(bits)
            extra+=bool(last and bits[last])
        assert credit>=a
    assert used and extra
    print('large records',batches,'with full',used,'partial after same full',extra)


if __name__=='__main__':
    small()
    direct()
    large()
