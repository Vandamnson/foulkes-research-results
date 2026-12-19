"""Check the two degree decoders against forward maps, including repeated degrees."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import isqrt
from random import Random


def encoded(c, base):
    return base+1+c//base,1+c%base


def forward(z, c, ranks, base):
    # z is decreasing. All ranks in this file start at 0.
    j = ranks[0]
    v = z[j]
    if len(ranks) == 1:
        code = (max(1,c),)
        lifted = [x+(x >= v and t != j) for t,x in enumerate(z)]
    else:
        k = ranks[1]
        u = z[k]
        code = encoded(c,base)
        lifted = [v+2 if t == j else u if t == k else x+(x>=u)+(x>v)
                  for t,x in enumerate(z)]
        assert lifted.count(v+2) == lifted.count(u) == 1
    b = sum(code)
    extra = sum(z)+len(z)+2*c-b-sum(lifted)
    assert extra >= (len(ranks)==2)
    lifted.sort(reverse=True)
    lifted[0] += extra
    assert sum(lifted)+b-len(z) == sum(z)+2*c
    return tuple(lifted),code


def end(y,t):
    while t+1<len(y) and y[t+1]==y[t]:
        t += 1
    return t


def start(y,t):
    while t and y[t-1]==y[t]:
        t -= 1
    return t


def decode(y,code,ranks,base):
    j = ranks[0]
    b = sum(code)
    n = len(y)
    if len(ranks)==1:
        ds = {j,end(y,j)+1}
        if j==0 and n>=2:
            ds.add(end(y,1)+1)
        for d in ds:
            if d<n:
                for c in ((0,1) if b==1 else (b,)):
                    extra = (n-1-d)+1+2*c-b
                    z = tuple(x-extra*(t==0)-(t<d) for t,x in enumerate(y))
                    yield z,c
    else:
        k = ranks[1]
        c = (code[0]-base-1)*base + code[1]-1
        for a in {j,start(y,j)-1}:
            for d in {k,end(y,k)+1}:
                if a>=0 and d<n:
                    extra = (n-1-d)+2*c-b-a
                    z = tuple(x-extra*(t==0)-2*(t<=a)-(a<t<d)
                              for t,x in enumerate(y))
                    yield z,c


def check(z,c,ranks,base):
    y,code = forward(z,c,ranks,base)
    candidates = set(decode(y,code,ranks,base))
    assert (z,c) in candidates, (z,c,ranks,y,code,candidates)
    assert len(candidates) <= (6 if len(ranks)==1 else 4)
    return y,code


def small():
    for nr in (1,2):
        total = 0
        maximum = 0
        collisions = 0
        for l in range(nr,9):
            for ranks in combinations(range(l),nr):
                counts = Counter()
                for z in combinations_with_replacement(range(3,10),l):
                    for c in ((0,1,2,5) if nr==1 else (17,18)):
                        counts[check(z[::-1],c,ranks,6)] += 1
                        total += 1
                maximum = max(maximum,max(counts.values()))
                collisions += sum(x>1 for x in counts.values())
        print("marks",nr,"inputs",total,"ambiguous outputs",collisions,
              "max actual fiber",maximum)
        assert maximum <= (6 if nr==1 else 4)


def big():
    rng = Random(523)
    n = 0
    for a in (10**19,10**64,10**131):
        base = isqrt(a-1)+1
        for _ in range(600):
            l = rng.randint(2,190)
            z = tuple(sorted((rng.randint(3,rng.choice((4,9,100,a//1000)))
                              for _ in range(l)),reverse=True))
            for nr in (1,2):
                c = rng.choice((0,1,2,9,base)) if nr==1 else rng.randint(100*base,a//1000)
                ranks = tuple(sorted(rng.sample(range(l),nr)))
                check(z,c,ranks,base)
                n+=1
    print("larger mixed lists",n)


if __name__ == "__main__":
    small()
    big()
