"""Odd transverse degree: compare successive exterior powers of U_(2u).
Only the standard library is used. The large check stores one Gaussian at a time.
"""
from argparse import ArgumentParser
from cluster import G, add, hw, mul


def step(prev, n, r):
    # [n choose r]_x = [n choose r-1]_x (1-x^(n-r+1))/(1-x^r)
    shift = n-r+1
    out = list(prev)+[0]*(shift-r)
    for i in range(shift, len(out)):
        out[i] -= prev[i-shift]
    for i in range(r, len(out)):
        out[i] += out[i-r]
    return out


def check(limit):
    cases = coefficients = 0
    for u in range(2,limit+1):
        n = 2*u+1
        prev = [1]*(n)
        for r in range(2,u+1):
            now = step(prev,n,r)
            offset = u+1-r
            assert now == now[::-1] and len(now) == len(prev)+2*offset
            half = len(now)//2
            diff = now[:half+1]
            for j in range(offset,half+1):
                diff[j] -= prev[j-offset]
            assert min(diff)>=0
            for j in range(2,len(diff)):
                assert diff[j]>=diff[j-2], (u,r,j,diff[j],diff[j-2])
            if u<=12:
                expected = add(G(n-r,r),G(n-r+1,r-1),-1)
                assert list(expected)==diff+diff[-2::-1]
                for t in (1,3,5,11,19):
                    assert min(hw(mul(expected,G(t,1))).values(),default=0)>=0
            cases+=1
            coefficients+=half+1
            prev=now
    print("successive exterior powers, u through",limit)
    print("differences",cases,"coefficients through center",coefficients)
    print("all nonnegative and increasing weakly within each parity through center")
    print("direct convolution cross-check through",min(limit,12))


if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('limit',nargs='?',type=int,default=128)
    check(ap.parse_args().limit)
