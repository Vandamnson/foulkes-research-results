"""Reverse Pieri calculation with the finite clipping in the four-position example."""
from collections import Counter
from itertools import combinations,combinations_with_replacement

I = range(4)


def partition(x):
    return min(x)>=0 and all(a>=b for a,b in zip(x,x[1:]))


def strip(start,t,vertical):
    choose = combinations if vertical else combinations_with_replacement
    result = Counter()
    for lam,m in start.items():
        for choices in choose(I,t):
            mu = tuple(x-choices.count(i) for i,x in enumerate(lam))
            if partition(mu) and (vertical or all(lam[i+1]<=mu[i] for i in range(3))):
                result[mu]+=m
    return result


def paths(v,gap):
    a=2*v+gap
    gamma=(v+gap,)*2+(v,)*2
    plus=minus=0
    for e in range(5):
        for j in range(e+1):
            for c in range((e-j)//2+1):
                r=e-j-2*c
                for omitted in combinations(I,j):
                    first=tuple(x-c-j+(i in omitted) for i,x in enumerate(gamma))
                    if not partition(first):
                        continue
                    # Invert the two ordinary Pieri rules.
                    ways=strip(strip({first:1},e,True),r,False)
                    for x,m in ways.items():
                        assert sum(x)==2*(a-e-j-c)
                        if x[0]==x[1] and x[2]==x[3]:
                            if r%2:
                                minus+=m
                            else:
                                plus+=m
    return plus,minus


def formula(v,gap):
    return min(v,4)-(gap==0 and v>=2)


if __name__=="__main__":
    table={}
    for v in range(1,6):
        for gap in (0,2,4,6):
            pos,neg=table[v,gap]=paths(v,gap)
            assert pos-neg==formula(v,gap),(v,gap,pos,neg)
            print("v gap",v,gap,"positive negative",pos,neg,"net",pos-neg)
    for v in range(1,15):
        for gap in range(0,22,2):
            assert paths(v,gap)==table[min(v,5),min(gap,6)]
    print("full signed counts checked for v<=14 and even gaps through 20")
