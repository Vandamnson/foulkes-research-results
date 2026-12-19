"""Independent exact coefficient checks for the profile bounds."""
from collections import Counter
from functools import cache
from itertools import product, permutations, combinations_with_replacement
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'dual-count'))
from small import ordinary, compositions, sign, partitions, centered
from rectangle import coeff, table


@cache
def character(profile,r,s):
    if not profile:
        return Counter({(0,)*(r+s):1})
    n = profile[0]
    k = profile.count(n)
    rest = character(profile[k:],r,s)
    one = [u+v for u,v in product(compositions(n,r),compositions(n,s))]
    result = Counter()
    for multiset in combinations_with_replacement(one,k):
        z = tuple(map(sum,zip(*multiset)))
        for e, count in rest.items():
            result[tuple(x+y for x,y in zip(z,e))] += count
    return result


def alt(weight):
    for pi in permutations(range(len(weight))):
        yield tuple(x+pi[i]-i for i,x in enumerate(weight)), sign(pi)


@cache
def profiles(rho,delta):
    c = sum(rho)
    r,s = len(rho),len(delta)
    assert c == sum(delta)
    out = []
    for profile in partitions(c,c//2,c):
        if min(profile)<2 or len(profile)<max(r,s):
            continue
        data = character(profile,r,s)
        mult = sum(e*f*data[u+v] for u,e in alt(rho) for v,f in alt(delta))
        assert mult >= 0
        if mult:
            pairs = sum(profile.count(i)==profile.count(i+1)==1 for i in set(profile))
            out.append((len(profile),mult,pairs))
    return out


def even(x):
    return x+x%2


def bounds(a,b,rho,delta):
    d = b-a
    data = profiles(rho,delta)
    H = sum(h for l,h,k in data if l<=a)
    bound = bonus = 0
    for l,h,k in data:
        if b < 2*(d+len(rho)+l)-1:
            continue
        reserve = even(max(d,rho[0]))
        if b >= even(max(d,l))+reserve:
            bound += h
        if b >= even(max(d+1,l))+reserve:
            bonus += k*h
    return H,bound,bonus


def check():
    stats = Counter()
    print('a b deficits excesses | S H lifted bonus T')
    for b in (6,8,10,12):
        a = b-1
        for c in range(2,min(7,b)+1):
            for rho in partitions(c,3,b):
                for u in range(min(2,c-1)+1):
                    delta = (c-u,)+(1,)*u
                    if len(rho)+len(delta)>a:
                        continue
                    lam = tuple(b+x for x in delta)+(b,)*(a-len(rho)-len(delta))
                    lam += tuple(b-x for x in reversed(rho) if x<b)
                    assert sum(lam)==a*b
                    S,T = ordinary(a,b,lam[1:]),ordinary(b,a,lam[1:])
                    H,covered,bonus = bounds(a,b,rho,delta)
                    assert 0<=S<=H and T>=covered+bonus and T>=S
                    stats['multirow grid'] += 1
                    stats['positive bonus'] += int(bonus>0)
                    stats['positive H fully lifted'] += int(H>0 and covered==H)
                    if b in (10,12) and rho==(3,2) and len(delta)<=2:
                        print(a,b,rho,delta,'|',S,H,covered,bonus,T)
        centered.cache_clear()
    for d,n,C in [(1,18,8),(2,18,8),(3,16,5)]:
        for b in range(6,n+1,2):
            a = b-d
            for c in range(2,min(b,C)+1):
                rho = delta = (c,)
                S = sum(min(x)>=2 for x in partitions(c,c,a))
                T = coeff(d,n,C,b,c)
                if d<=2 and b<=10:
                    tail = (b,)*(a-2)+((b-c,) if c<b else ())
                    assert (S,T)==(ordinary(a,b,tail),ordinary(b,a,tail))
                    stats['two independent extractions'] += 1
                H,covered,bonus = bounds(a,b,rho,delta)
                assert S<=H and T>=covered+bonus and T>=S
                stats["strict scalar upper bound"] += int(S<H)
                stats['one row each grid'] += 1
                if b==n and c==5:
                    print(a,b,rho,delta,'|',S,H,covered,bonus,T)
        table.cache_clear()
    print(dict(sorted(stats.items())))


if __name__ == '__main__':
    assert __debug__
    check()
