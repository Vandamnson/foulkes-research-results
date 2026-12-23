"""Compare each new height and width using three independent counts."""
from collections import Counter
from math import comb
from threshold import direct, subset
from pairing import compact, polynomial
assert __debug__


def subtract(a,b):
    d = Counter(a)
    d.subtract(b)
    return compact(d)


def main():
    total = negative = layers = positive = enumerated = 0
    for k in range(1,14):
        box = {}
        for H in range(11):
            for W in range(11):
                if max(H,W)<=8:
                    box[H,W] = direct(H,W,k)
                for j in range(1,6):
                    if max(H,W)+j<=8:
                        for u,c in ((H+j,W),(H,W+j),(H+j-1,W),(H,W+j-1)):
                            if (u,c) not in box:
                                box[u,c] = direct(u,c,k)
                    for r in range(1,H+j+2):
                        a,b = subset(H+j,W,r,k),subset(H,W+j,r,k)
                        v = subtract(a,b)
                        total += 1
                        bad = bool(b) and W-H<k-1
                        assert bool(b)==(H>=r and W+j>=k+r-1)
                        assert (min(v.values(),default=0)<0)==bad
                        if bad:
                            negative += 1
                            if W>=k+r-1:
                                assert v[W+1+(r-1)*k+comb(r-1,2)]==-1
                        left = subtract(a,subset(H+j-1,W,r,k))
                        right = subtract(b,subset(H,W+j-1,r,k))
                        step = subtract(left,right)
                        if max(H,W)+j<=8:
                            def get(u,c):
                                return box[u,c][r] if r<=u else {}
                            assert left==subtract(get(H+j,W),get(H+j-1,W))
                            assert right==subtract(get(H,W+j),get(H,W+j-1))
                            enumerated += 1
                        if W-H>=k-1:
                            assert min(step.values(),default=0)>=0
                            positive += 1
                        if H>=r and W>=k+r-1:
                            h,w = H-r,W-k-r+1
                            d = polynomial(k-1,1,w,h,r-1,j)
                            off = r*k+comb(r,2)+h+j
                            assert step=={n+off:c for n,c in compact(d).items()}
                            layers += 1
        subset.cache_clear()
    print("whole comparisons",total,"negative somewhere",negative)
    print("new layers in guaranteed range",positive)
    print("layer identities checked against largest part formula",layers)
    print("pairs of layers also enumerated directly",enumerated)


if __name__=="__main__":
    main()
