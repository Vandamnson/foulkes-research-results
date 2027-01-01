"""Mode supply and reversible list operations in Narrow.md and Wide.md."""
from collections import Counter
from itertools import combinations, product
from math import comb, log1p
from random import Random


if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def N(h, l):
    return comb(h+l-1, l) if h else int(l==0)


def narrow():
    modes = ratios = avoided = 0
    for d in (17, 19, 32, 50, 80, 125):
        for h in (d, d+5, 3*d, d*d//2, d*d-1, d*d, d**4, 2**(2*d)):
            if h>=d*d:
                candidates = [h, h*4*d//(4*d+h.bit_length()//2)]
            else:
                candidates = [d, max(d,2*h//3), h-1, h]
            for t in sorted(set(candidates)):
                if t<d:
                    continue
                assert N(t,d-1)>=h
                q = h-t
                if h>=d*d:
                    m = q
                    assert t**(4*d)*h >= h**(4*d)
                else:
                    m = min(q,int(h*log1p(h/d)/(20*d)))
                for l in range(1,d):
                    if q==m:
                        count = N(t,l)
                    else:
                        bound = min(l,20*q*d//h)
                        count = sum(N(q-m,j)*N(t,l-j) for j in range(bound+1))
                        assert 10*count>=9*N(h-m,l)
                    if l==d-1:
                        count -= h
                    for g in sorted({1,l,max(1,l//2)}):
                        assert count>=N(h-g,l-g)
                        modes += 1
                        avoided += int(m>0)
                assert N(h,d)*(h-1)*d == N(h-1,d-1)*(h+d-1)*(h+d-2)
                assert N(h,d)>3*N(h-1,d-1)
                ratios += 1
    print("Mode comparisons, with some letters omitted, ground ratios",
          modes, avoided, ratios)


def fill(target, caps, degree):
    n = len(caps)
    w = [sum(x[i]*y for x,y in target.items()) for i in range(n)]
    assert all(t>=v for t,v in zip(caps,w))
    pure = [(t-v)//degree for t,v in zip(caps,w)]
    rem = [(t-v)%degree for t,v in zip(caps,w)]
    assert sum(rem)%degree==0
    return pure, rem


def unpack(pure, rem, degree):
    result = Counter()
    for i,n in enumerate(pure):
        result[tuple(degree*int(j==i) for j in range(len(pure)))] += n
    letters = [i for i,n in enumerate(rem) for _ in range(n)]
    for j in range(0,len(letters),degree):
        result[tuple(letters[j:j+degree].count(i) for i in range(len(pure)))] += 1
    return result


def coding():
    rng = Random(53131)
    count = merge = 0
    for g,k in product(range(1,4), range(2,7)):
        d = g+k
        types = [(x,y,k-x-y) for x in range(1,k+1) for y in range(k-x+1)]
        for _ in range(18):
            source = Counter({x:rng.randint(1,5) for x in types})
            group = rng.sample(types, min(6,len(types)//2*2))
            caps = [sum(n*x[i] for x,n in source.items()) for i in range(3)]
            caps = [sum(source.values())]*g+caps
            caps = [v+rng.randint(0,3*d) for v in caps]
            caps[0] += -sum(caps)%d
            seen = set()
            for choice in combinations(group,len(group)//2):
                target = Counter()
                for x,n in source.items():
                    target[(1,)*g+x] += n-int(x in group)
                    if x in group:
                        u = 1 if x in choice else -1
                        target[(1+u,)+(1,)*(g-1)+(x[0]-u,)+x[1:]] += 1
                pure,rem = fill(target,caps,d)
                extra = unpack(pure,rem,d)
                merge += bool(extra & target)
                full = extra+target
                assert [sum(x[i]*n for x,n in full.items())
                        for i in range(len(caps))]==caps
                assert all(sum(x)==d for x in full)
                decoded = Counter()
                picked = set()
                for x,n in (full-unpack(pure,rem,d)).items():
                    y = (x[g]+x[0]-1,)+x[g+1:]
                    decoded[y] += n
                    if x[0]==2:
                        picked.add(y)
                assert decoded==source and picked==set(choice)
                key = tuple(sorted(full.items()))
                assert key not in seen
                seen.add(key)
                count += 1
    print("Completed lists inverted, including filler overlaps",count,merge)


if __name__=="__main__":
    narrow()
    coding()
