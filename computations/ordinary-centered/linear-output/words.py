"""Solve coefficient systems over Q and evaluate labeled competing words."""
from coefficients import data
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,permutations
from math import comb


def solve(s,e,n):
    M = len(n)
    words,rows,target = data(s,M)
    values = {("c",0):-F(e,2*s),("u",0,1):F(e,2*s*n[1]),("b",0):-F(e,s*n[0])}
    if s>1: values["f",] = F(e-s,2*s*(s-1))
    eq = [(d,0) for d in rows]+[({j:1},values.get(k,0)) for k,j in target.items()]
    pivots = {}
    for d,b in eq:
        b = F(b)
        r = {i:F(a) for i,a in d.items()}
        while r:
            p = max(r)
            k = r[p]
            if p not in pivots:
                pivots[p] = {i:a/k for i,a in r.items() if i!=p},b/k
                break
            v,c = pivots[p]
            del r[p]
            b -= k*c
            for j,a in v.items():
                x = r.get(j,0)-k*a
                if x: r[j]=x
                else: r.pop(j,None)
        else:
            raise AssertionError("dependent")
    answer = [F(0)]*len(words)
    for p,(v,b) in sorted(pivots.items()):
        answer[p] = b-sum(a*answer[i] for i,a in v.items())
    assert all(sum(answer[i]*a for i,a in d.items())==b for d,b in eq)
    poly = {}
    for w,c in zip(words,answer):
        if c:
            for w0 in set(permutations(w[:s])):
                poly[w0+w[s:]]=c
    # Check unsorted translation equations.
    D = Counter()
    for w,c in poly.items():
        for i,h in enumerate(w):
            if h: D[w[:i]+(h-1,)+w[i+1:]]+=h*c
    assert not any(D.values())
    return poly


def lower(poly,N,w):
    # Total exponent increase determines the divided lowering power.
    result = F(0)
    for u,c in poly.items():
        a = 1
        for i,j,n in zip(u,w,N):
            if i>j: break
            a *= comb(n-i,j-i)
        else: result+=a*c
    return result


def test(e,n):
    s = 1 if e==1 else 2+e%2
    N = (2,)*s+n
    P = solve(s,e,n)
    w = (1,)*len(N)
    assert lower(P,N,w)==1
    count = 0
    within = F(0)
    for i,d in enumerate(N):
        for r in range(1 if d>=3 else 0,min(d-1,len(N)-1)+1):
            for losses in combinations([j for j in range(len(N)) if j!=i],r):
                quads = sum(j<s for j in losses)
                if d==2:
                    if r>quads: continue
                elif not quads or (quads==1 and any(N[j]>=d for j in losses)): continue
                word = tuple(d if j==i else 0 if j in losses else 1 for j in range(len(N)))
                value = lower(P,N,word)
                if d==2 and r==1: within+=value
                else: assert not value,(e,n,i,losses,value)
                count += 1
    assert within == F(e-s,2)
    print("e",e,"higher degrees",n,"terms",len(P),"competitors",count,
          "paired correction",within)


if __name__=="__main__":
    for n in [(3,)*5,(3,4,5,6,7),(3,3,4,4,6,7)]:
        for e in (1,2,3,6,7): test(e,n)
