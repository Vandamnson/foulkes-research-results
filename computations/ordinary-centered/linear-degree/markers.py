"""Test different marker sums and auxiliary counts in one target, Section 6."""
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scalar-windows"))
from shear import clean, differences, multiply, raising, scalar, split

Z = (0,0,0)


def lift(f,p,M,a,r,b):
    # Coordinates x,y only. Two ordered input sites, then the two auxiliary ones.
    def var(j):
        return {tuple(int(i==j) for i in range(8)):1}

    def sub(first,second):
        out = defaultdict(int,first)
        for e,c in second.items():
            out[e] -= c
        return clean(out)

    x = sub(var(4),var(6))
    y = sub(var(5),var(7))
    terms = [var(0),sub(multiply(x,var(1)),multiply(y,var(0))),
             var(2),sub(multiply(x,var(3)),multiply(y,var(2)))]
    answer = defaultdict(Fraction)
    for (u,v),c in f.items():
        base = {(0,)*8:c}
        for n,mon in zip(u[:2]+v[:2]+(M-p,),terms+[x]):
            for _ in range(n):
                base = multiply(base,mon)
        for w,d in base.items():
            bulk = (w[:2]+(0,),w[2:4]+(0,))+(Z,)*(b-2-2*r)
            for first,x1 in split(w[4:6]+(0,),r,a):
                for last,x2 in split(w[6:]+(0,),r,a):
                    answer[tuple(sorted(bulk+first+last))] += d*x1*x2
    return clean(answer)


def tags(A,M):
    r = (M+A-1)//A
    q,s = divmod(M//2,r)
    return (2*q,)*(r-s)+(2*q+2,)*s


def project(out,t):
    saved = {}
    for u,c in out.items():
        key = list(u)
        for i in t:
            if (i,0,0) not in key:
                break
            key.remove((i,0,0))
        else:
            saved[tuple(key)] = c
    return saved


def check():
    stats = Counter()
    for a in range(10,16):
        A = 2*(a//2)
        b = 8
        for p in (1,2):
            for m in range(A+2+p%2,2*A+p%2+1,2):
                vectors = {}
                for q in range(p%2,6,2):
                    if q+p>=min(t[0] for t in [tags(A,m-p%2-2*j) for j in range(q//2+1)]):
                        break
                    M = m-q
                    r = len(tags(A,M))
                    f = differences(q,p)
                    assert all(not raising(f,s,None) for s in (0,1))
                    out = lift(f,p,M,a,r,b)
                    assert out and all(sum(x for x,y,z in u)==m for u in out)
                    assert all(not raising(out,s,t) for s,t in [(0,None),(1,None),(1,0)])
                    assert all(sum(v)<=a for u in out for v in u)
                    vectors[M] = (f,out)
                if len(vectors)<2:
                    continue
                stats["joint systems"] += 1
                stats["several auxiliary counts"] += len({len(tags(A,M)) for M in vectors})>1
                for M,(f,out) in vectors.items():
                    t = tags(A,M)
                    r = len(t)
                    assert all(max(map(sum,u))<min(t) for g,_ in vectors.values() for u in g)
                    factor = scalar((0,)*r+t,r,a)
                    assert factor>0
                    want = {tuple(sorted(u+(Z,)*(b-r-2))):v*factor for u,v in f.items()}
                    assert project(out,t)==want
                    stats["recovered diagonal blocks"] += 1
                    for other,(_,cols) in vectors.items():
                        if other<M:
                            assert not project(cols,t)
                            stats["zero blocks"] += 1
                        if other>M and project(cols,t):
                            stats["nonzero opposite blocks"] += 1
    assert stats["nonzero opposite blocks"] and stats["several auxiliary counts"]
    for key in sorted(stats):
        print(key,stats[key])


if __name__=="__main__":
    check()
