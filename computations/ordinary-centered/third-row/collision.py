"""Group algebra check with arbitrary singleton parts and transposition lengths."""
from collections import Counter
from functools import cache
from itertools import combinations,permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-sites"))
from recurrence import multiply,swap,embed,cycles,canon,z,add
assert __debug__


def length(p):
    return len(p)-len(cycles(p))


@cache
def blocks(n):
    classes={}
    for p in permutations(range(n)):
        r=tuple(sorted(cycles(p)))
        v=(-1)**len(r)*(n+2*r.count(1)-r.count(3))
        classes.setdefault((r,v),[]).append((p,v*z(r)))
    return classes


def test(m,tally):
    labels=tuple(range(1,m+1))

    @cache
    def central(B):
        if not B:
            return Counter({tuple(range(m+1)):1})
        f=central(B[1:]).copy()
        for r in range(1,len(B)+1):
            for a in combinations(B[1:],r-1):
                rest=central(tuple(i for i in B[1:] if i not in a))
                for cls in blocks(r).values():
                    for p,w in cls:
                        u=embed(m+1,p,B[:1]+a)
                        for v,c in rest.items():
                            f[multiply(u,v)]+=w*c
        return f

    @cache
    def marked(p):
        f=Counter()
        for a in permutations(labels,len(p)-1):
            u=embed(m+1,p,(0,)+a)
            for v,c in central(tuple(i for i in labels if i not in a)).items():
                f[multiply(u,v)]+=c
        return f

    for j in range(1,m+1):
        seen=set()
        for p in permutations(range(j+1)):
            if p[j]!=0 or 1 in cycles(p):
                continue
            key=cycles(p)[0],tuple(sorted(cycles(p)[1:]))
            if key in seen:
                continue
            seen.add(key)
            q=tuple(0 if v==j else v for v in p[:-1])
            assert length(q)==length(p)-1
            left=Counter()
            for b in labels:
                for v,c in marked(q).items():
                    left[multiply(swap(m+1,b),v)]+=c
            right=marked(p).copy()
            splits=0
            for b in range(1,j):
                hit=multiply(swap(j,b),q)
                assert length(hit)-length(p) in (0,-2)
                if length(hit)==length(p)-2:
                    tally["split"]+=1
                    splits+=1
                else:
                    tally["merge"]+=1
                add(right,marked(hit))
            assert splits==key[0]-2
            for h in range(1,m-j+2):
                for r,w in blocks(h):
                    for i,t in enumerate(r):
                        ext=canon((t,)+r[:i]+r[i+1:])
                        merged=multiply(swap(j+h,j),q+tuple(j+v for v in ext))
                        assert length(merged)-length(p)==h-len(r)
                        add(right,marked(merged),w*t)
                        tally["blocks"]+=1
                        tally["singletons mixed with longer cycles"]+=int(1 in r and max(r)>1)
            assert left==right
            tally["recurrences"]+=1
            tally["permutation coefficients"]+=len(left.keys()|right.keys())


if __name__=="__main__":
    tally=Counter()
    for m in range(1,7):
        test(m,tally)
    for key in sorted(tally):
        print(key,tally[key])
    assert min(tally.values())>0
