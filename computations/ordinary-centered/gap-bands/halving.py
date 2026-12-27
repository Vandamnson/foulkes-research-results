"""Empty level groups, parity records and a direct inverse enumeration."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from random import Random

assert __debug__
rng=Random(2712)


def compositions(n,t):
    if t==1:
        yield (n,)
    else:
        for u in range(n+1):
            for v in compositions(n-u,t-1):
                yield (u,)+v


def inverse_sums():
    cases=0
    for n in range(1,6):
        for D in range(1,8):
            for u in range(1,7):
                for gaps in compositions(D,n):
                    total=sum(prod(comb(x+y,x) for x,y in zip(gaps,t))
                              for t in compositions(u,n))
                    assert total==comb(D+u+n-1,u)
                    assert Fraction(total,comb(D+u,u))<=Fraction(D+u,D)**n
                    cases+=1
    print('individual inverse sums',cases)


def group(k):
    return 1<<(k.bit_length()-1)


def plan(start,remaining,losses,factor):
    now=start.copy()
    bits={f:[] for f in start}
    def available():
        return [f for f,w in sorted(now.items()) if w>=factor*(f+losses.get(f,0))]
    while remaining:
        possible=[f for f in available() if (now[f]+1)//2<=remaining]
        if not possible:
            break
        f=min(possible)
        bits[f].append(now[f]%2)
        remaining-=(now[f]+1)//2
        now[f]//=2
    choices=available() if remaining else [None]
    for last in choices:
        out=now.copy()
        if last:
            assert remaining<(out[last]+1)//2
            out[last]-=remaining
        yield out,{f:tuple(b) for f,b in bits.items() if b},last,remaining


def recover(out,bits,last,u):
    start=out.copy()
    if last:
        start[last]+=u
    for f in bits:
        for b in reversed(bits[f]):
            start[f]=2*start[f]+b
    return start


def exhaustive():
    # A smaller availability factor permits full and partial moves at low sizes.
    # Record actual occupied levels, including groups with equal degrees.
    a=11
    bottom=0
    tested=Counter()
    for n in range(1,5):
        for old in combinations_with_replacement(range(1,a+5),n):
            if old[-1]<=a:
                continue
            table={}
            for t in range(bottom+1,old[-1]):
                if t not in old:
                    k=sum(v>t for v in old)
                    table.setdefault(group(k),[]).append(t)
            start={f:len(ts) for f,ts in table.items()}
            for new,bits,last,u in plan(start,old[-1]-a,{},2):
                assert recover(new,bits,last,u)==start
                for sets in product(*(combinations(v,start[f]-new[f])
                                      for f,v in table.items())):
                    removed=sorted(sum(sets,()))
                    shifted=tuple(v-sum(t<v for t in removed) for v in old)
                    assert len(set(shifted))==len(set(old)) and shifted[-1]==a
                    reverse=[None]+[t for t in range(1,old[-1]+1) if t not in removed]
                    assert tuple(reverse[t] for t in shifted)==old
                    cost=sum(old)-sum(shifted)
                    paid=sum(f*(start[f]-new[f]) for f in start)
                    assert paid<=cost<2*paid
                    tested[bool(bits),bool(last)]+=1
    assert all(tested[c] for c in [(True,True),(True,False),(False,True)])
    print('toy reversals by full/partial flags',dict(sorted(tested.items())))


def large():
    tests=full=partial=several=0
    longest=0
    for exponent in (128,160,192,256,512):
        a=2**exponent
        for _ in range(180):
            b=exponent-120
            groups=sorted({1,2**rng.randrange(b)}|
                          {2**rng.randrange(b) for _ in range(9)})
            P=2**b
            lower=a-4*a//5-P
            n=len(groups)
            g=rng.randrange(1,2**rng.randrange(8,2*exponent-128))
            cut=sorted([0,lower+g]+[rng.randrange(lower+g) for j in range(n-1)])
            start={f:cut[j+1]-cut[j] for j,f in enumerate(groups)}
            losses={f:rng.randrange(a//(n*2**50)) for f in groups}
            total=0
            for out,bits,last,u in plan(start,g,losses,2**40):
                assert recover(out,bits,last,u)==start and sum(out.values())==lower
                assert sum(start[f]-out[f] for f in groups)==g
                used=[f for f in groups if out[f]!=start[f]]
                for f in used:
                    assert out[f]>=2**39*(f+losses[f])
                    assert start[f]>=out[f]*2**len(bits.get(f,()))
                if last:
                    assert u and u<=out[last]
                    total+=16*(out[last]+u)
                else:
                    total+=a
                full+=bool(bits)
                partial+=bool(last)
                several+=len(used)>1
                tests+=1
                longest=max(longest,sum(map(len,bits.values())))
            assert total>=a
    assert partial and several and full
    print('large width records',tests,'with full',full,'partial',partial,
          'several groups',several,'maximum full steps',longest)


if __name__=='__main__':
    inverse_sums()
    exhaustive()
    large()
