"""Rank certificate for one path attached to a pair, plus a fresh pair."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import isqrt
from random import Random

prime = 10007
assert all(prime % j for j in range(2, isqrt(prime)+1))


def coefficient(triples, columns):
    # Binary columns (t,1). The cyclic order includes the Laplace sign.
    dp = {0: 1}
    for tri in triples:
        out = Counter()
        for mask, c in dp.items():
            for i in range(3):
                j, k, l = tri[i:]+tri[:i]
                if not mask >> j & 1:
                    out[mask | (1 << j)] += c*(columns[k]-columns[l])
        dp = out
    return dp.get((1 << len(triples))-1, 0)


if __name__ == "__main__":
    n = 6
    d=[4,3,2]+[3]*(n-3)
    v=[x-1 for x in d]
    a=[1]
    for k in v:
        a=[sum(a[max(0,j-k):j+1]) for j in range(len(a)+k)]
    r=a[n]-a[n-1]
    R=Random(19427)
    pts = [[R.randrange(prime) for i in range(n)] for _ in range(r)]
    piv={}
    count=0
    for triples in combinations_with_replacement(combinations(range(n),3),n):
        if any(sum(i in t for t in triples)!=d[i] for i in range(n)):
            continue
        count +=1
        row=[coefficient(triples,p) %prime for p in pts]
        for i in range(r):
            if not row[i]: continue
            if i not in piv:
                inv=pow(row[i],-1,prime)
                piv[i]=[v*inv%prime for v in row]
                print("pivot",i," ".join("".join(map(str,t)) for t in triples))
                break
            row=[(v-row[i]*w)%prime for v,w in zip(row,piv[i])]
        if len(piv)==r: break
    print("degrees", v, "triples tested", count, "rank", len(piv), "dimension", r)
    assert len(piv) == r == 12
