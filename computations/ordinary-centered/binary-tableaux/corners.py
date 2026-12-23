"""Check consecutive rectangles by corners, marked parts, and tableau descents."""
from collections import Counter
from functools import cache
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import G, mul
assert __debug__


@cache
def tableau(shape,last=-1):
    # Remove the largest cell, remembering the row of the next cell.
    if not shape:
        return {0:1}
    out = Counter()
    n = sum(shape)
    for i,x in enumerate(shape):
        if i+1<len(shape) and x==shape[i+1]:
            continue
        child = shape[:i]+(x-1,)+shape[i+1:]
        if child[-1]==0:
            child = child[:-1]
        extra = n if last>i else 0
        for b,d in tableau(child,i).items():
            out[b+extra] += d
    return dict(out)


def difference(x,y):
    v = Counter(x)
    v.subtract(y)
    return {k:d for k,d in v.items() if d}


@cache
def by_corners(h,w,r):
    ans = Counter()
    def visit(rows,bound,area,count):
        if count>=r:
            ans[area] += comb(count-1,r-1)
        if rows:
            for x in range(1,bound+1):
                visit(rows-1,x,area+x,count+int(not count or x<bound))
    visit(h,w,0,0)
    return dict(ans)


@cache
def alternating(h,w,r):
    if h<r or w<r:
        return {}
    a = Counter()
    for j in range(r,min(h,w)+1):
        shift = comb(j+1,2)
        for k,val in enumerate(mul(G(w-j,j),G(w,h-j))):
            a[shift+k] += (-1)**(j-r)*val
    return {b:d for b,d in a.items() if d}


def hook(H,W,r):
    assert 1<=H<W
    if r>H:
        return {}
    return tableau((W-r,H-r+1)+(1,)*(r-1))


def main():
    cases = direct = terms = 0
    for W in range(2,23):
        for H in range(1,W):
            for r in range(1,H+2):
                x = alternating(H,W-1,r)
                y = alternating(H-1,W,r)
                if W<=10:
                    assert x==by_corners(H,W-1,r)
                    assert y==by_corners(H-1,W,r)
                    direct += 1
                z = hook(H,W,r)
                assert difference(x,y)==z,(H,W,r)
                cases += 1
                terms += len(z)
    print("consecutive differences",cases,"with direct corner enumeration",direct)
    print("nonzero tableau coefficients",terms)
    print("at (8,11), L=8, v=1 and B=7")
    ans = 0
    for H in (1,2,3):
        W = 12-H
        value = hook(H,W,2).get(6,0)
        ans += value
        print("H",H,"W",W,"tableaux at major index 6",value)
    assert ans==5
    print("total correction",ans)


if __name__=="__main__":
    main()
