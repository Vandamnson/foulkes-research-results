"""Check the sharp adjacent comparison, also by enumerating the diagrams."""
from functools import cache
from math import comb
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'binary-tableaux'))
from corners import G, mul, difference, hook
assert __debug__


@cache
def subset(h,w,r,k):
    if k>w or r>min(h,w-k+1):
        return {}
    # F_r is the alternating tail beginning at j=r of the marked subset count.
    d = w-k+1
    shifted = k*r+comb(r,2)
    out = Counter({shifted+i:v for i,v in enumerate(mul(G(d-r,r),G(w,h-r)))})
    out.subtract(subset(h,w,r+1,k))
    assert min(out.values())>=0
    return {b:v for b,v in out.items() if v}


def direct(h,w,k):
    output = [Counter() for _ in range(h+1)]
    def visit(s,left,bound,c):
        for r in range(1,c+1):
            output[r][s] += comb(c-1,r-1)
        if left:
            for t in range(1,bound+1):
                visit(s+t,left-1,t,c+int(t>=k and (left==h or t<bound)))
    visit(0,h,w,0)
    return output


def main():
    n = bad = restricted = checked = sharp = 0
    for W in range(2,25):
        for H in range(1,W):
            for k in range(1,W+1):
                if W<=8:
                    left = direct(H,W-1,k)
                    right = direct(H-1,W,k)
                for r in range(1,H+1):
                    a = subset(H,W-1,r,k)
                    b = subset(H-1,W,r,k)
                    if W<=8:
                        assert a==left[r] and b==(right[r] if r<H else {})
                        checked += 1
                    v = difference(a,b)
                    if k==1:
                        assert v==hook(H,W,r)
                    n += 1
                    invalid = min(v.values(),default=0)<0
                    bad += invalid
                    assert invalid == (bool(b) and W-H<k-1),(H,W,r,k)
                    if W-H==k-1 and b:
                        sharp += 1
                    if W-H>=k:
                        assert not invalid,(H,W,r,k)
                        restricted += 1
        subset.cache_clear()
    x = difference(subset(3,3,1,3),subset(2,4,1,3))
    assert x[4]==-1
    print("all comparisons",n,"negative somewhere",bad)
    print("comparisons W-H >= k",restricted,"negative somewhere",0)
    print("nonempty comparisons W-H = k-1",sharp)
    print("comparisons also enumerated",checked)
    print("H=3 W=4 r=1 k=3 at area 4",x[4])


if __name__=="__main__":
    main()
