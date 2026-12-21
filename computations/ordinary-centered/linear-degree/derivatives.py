"""Exact ranks for the translation and scalar derivative steps of Section 6."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, prod
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scalar-labels"))
from polarize import clean, raising, split


def translate(sites,J,g):
    out = defaultdict(F)
    for losses in product(*(range(k+1) for x,k,z in sites)):
        d = sum(losses)
        c = (-1)**d*prod(comb(k,i) for (x,k,z),i in zip(sites,losses))
        old = tuple((x+1,k-i,0) for (x,k,z),i in zip(sites,losses))
        for aux,scale in split((0,d,0),g,J):
            out[tuple(sorted(old+aux))] += c*scale
    f = clean(out)
    assert not raising(f,1,None)
    recovered = {tuple((x-1,k,0) for x,k,z in u if x):val for u,val in f.items()
                 if all(x or k==0 for x,k,z in u)}
    assert recovered=={sites:1}
    return f


def basis(family):
    table = {}
    for f in family:
        v = defaultdict(F,f)
        while v:
            pivot = max(v)
            val = v[pivot]
            if pivot not in table:
                table[pivot] = {k:c/val for k,c in v.items()}
                break
            for k,c in table[pivot].items():
                v[k] -= c*val
                if not v[k]:
                    del v[k]
    return list(table.values())


def check():
    stats = Counter()
    for n in (2,3,4):
        J = 2
        for p in range(1,5):
            choices = [(x,k,0) for x in range(4) for k in range(J)]
            for s in range(1,3*n+1):
                raw = [w for w in combinations_with_replacement(choices,n)
                       if sum(u[0] for u in w)==s and sum(u[1] for u in w)==p]
                if not raw:
                    continue
                image = basis(translate(w,J,(p+J-1)//J) for w in raw)
                assert len(image)==len(raw)
                strata = Counter()
                u = 0
                while image:
                    assert u<=s+n
                    assert all(not raising(f,1,None) for f in image)
                    assert all(sum(x for x,k,z in term)==s+n-u for f in image for term in f)
                    nxt = basis(raising(f,0,None) for f in image)
                    if len(nxt)<len(image):
                        strata[s+n-u] += len(image)-len(nxt)
                    image = nxt
                    u += 1
                assert sum(strata.values())==len(raw)
                assert 2*max(sum(k for j,k in strata.items() if j%2==e) for e in [0,1])>=len(raw)
                stats["systems"] += 1
                stats["input dimensions"] += len(raw)
                stats["several derivative orders"] += len(strata)>1
                stats["both parities"] += len({j%2 for j in strata})==2
    for key in sorted(stats):
        print(key,stats[key])


if __name__=="__main__":
    check()
