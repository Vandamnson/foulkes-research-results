"""Section 3. Weight counts before merging and after assigning distinct pairs."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from math import factorial
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import decompose, kostka, partitions


def compositions(k,r):
    if r==1:
        yield (k,)
    else:
        for i in range(k+1):
            for rest in compositions(k-i,r-1):
                yield (i,)+rest


@cache
def group(k,c,r):
    # Weights of Sym^c(Sym^k) in r letters.
    rows = tuple(compositions(k,r))
    return Counter(tuple(map(sum,zip(*w))) for w in combinations_with_replacement(rows,c))


def times(f,g):
    out = Counter()
    for u,i in f.items():
        for v,j in g.items():
            out[tuple(x+y for x,y in zip(u,v))] += i*j
    return out


def check():
    stats = Counter()
    for groups in [[(1,4),(1,3)],[(1,2),(3,2)],[(1,5),(2,2)],
                   [(1,3),(1,2),(2,2)],[(1,4),(2,3)],[(1,6),(1,2),(3,1)],
                   [(1,2),(1,2),(4,2)],[(1,3),(3,2),(2,1)],[(1,2),(5,2)]]:
        p = sum(k*c for k,c in groups)
        merged = tuple(sorted([d for k,c in groups for d in ([c] if k==1 else [k]*c)],
                              reverse=True))
        q = len(merged)
        weights = Counter({(0,)*q:1})
        for k,c in groups:
            block = group(k,c,q)
            if k==1:
                assert block==Counter(compositions(c,q))
            weights = times(weights,block)
        shapes = list(partitions(p,q))
        orig = decompose(shapes,lambda w: weights[w+(0,)*(q-len(w))])
        for mu in shapes:
            mid = kostka(mu,merged)
            assert orig[mu]<=mid
            stats["splittings"] += 1
            stats["strict splittings"] += orig[mu]<mid
            for new in partitions(p,p):
                K = len(new)
                if K<2*q or K*new[0]>2*p:
                    continue
                after = kostka(mu,new)
                assert mid<=after
                stats["comparisons"] += 1
                stats["positive inputs"] += orig[mu]>0
                stats["strict comparisons"] += mid<after
    # With q<K but q too close to K, the width condition alone is insufficient.
    old,new = (3,3,3),(4,2,2,1)
    assert len(old)<len(new) and new[0]*len(new)<=2*sum(new)
    assert kostka(old,old)==1 and kostka(old,new)==0
    stats["insufficient separation"] = 1
    for key in sorted(stats):
        print(key,stats[key])


def layout():
    rng = Random(127)
    total = repeated = 0
    for K in (23,39,67,96,171):
        U = 3*K
        for _ in range(80):
            p = rng.randrange(64*K,88*K)
            assert (U*p)**(K-1) > (32*K)**(K-1)*factorial(K)*8**K
            used = set()
            left = p
            for j in range(1,K):
                last = j==K-1
                dev = K*(p-left)-(j-1)*p
                assert 8*abs(dev)<=p
                lo = (7*p+8*K-1)//(8*K)
                hi = (9*p)//(8*K)
                if not last:
                    if dev>=0:
                        hi = p//K
                    else:
                        lo = (p+K-1)//K
                exclusions = 2*K+U if last else K
                assert (U*(hi-lo+1)-exclusions)*32*K>=U*p
                while True:
                    x,k = rng.randrange(1,U+1),rng.randrange(lo,hi+1)
                    if (x,k) in used:
                        continue
                    if last and ((x,left-k) in used or k==left-k):
                        continue
                    break
                used.add((x,k))
                left -= k
                if last:
                    used.add((x,left))
            assert len(used)==K and sum(k for x,k in used)==p
            assert all(p<=2*K*k<=4*p for x,k in used)
            assert sum(x for x,k in used)<=K*U
            total += 1
            repeated += len({k for x,k in used})<K
    print("Distinct pair layouts and layouts with repeated vector degree",total,repeated)


if __name__=="__main__":
    check()
    layout()
