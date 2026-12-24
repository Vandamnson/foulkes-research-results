"""Exact multiplicities of small triangles and parameters of the growing families."""
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-deviations"))
from exact import reference
assert __debug__


def triangle(h, t):
    lengths = [1+t*(h-i) for i in range(h+1)]
    n = sum(lengths)
    M = sum(v*(v-1)//2 for v in lengths)
    Q = sum(i*v for i, v in enumerate(lengths))
    assert n == h+1+t*h*(h+1)//2
    return n, M, Q


def finite():
    print("small triangles: h t r extras gap a S T")
    for h,t,r,m,g in [(1,2,1,1,1), (1,2,1,3,2), (1,3,1,2,2),
                      (1,4,1,2,1), (2,2,1,1,1), (1,2,3,1,1),
                      (1,2,3,2,1), (1,3,3,1,1)]:
        n, M, Q = triangle(h,t)
        L = n+m
        a = L+1 if r == 1 else L
        b = a+g
        tail = (M+r,Q+r)+(r+1,)*m+(r,)*(n-3)
        lam = (a*b-sum(tail),)+tail
        assert lam[0] >= lam[1] and b-r >= t*h
        S, T = reference(lam, a, b), reference(lam, b, a)
        print(h,t,r,m,g,a,S,T)
        assert S == 1 and T >= S
        if r == 1:
            assert T == 1


def sizes():
    print("growing families: h r N/n m/L D/a XY/N a/(NY)")
    for h in [8, 16, 32, 64, 128, 256, 512, 1024]:
        n, M, Q = triangle(h, 2**h)
        m = n*isqrt(h)
        g = isqrt((n*n)//h)
        L = n+m
        for r in sorted({1, 3, 3+2*isqrt(isqrt(h))}):
            if (r-1)*g >= n:
                continue
            a = 2*L if r == 1 else L
            b = a+g
            D = m+r*(b-L)
            N = b-D
            assert N == n-(r-1)*g
            assert (r == 1 or a == L) and Q >= 1
            for j in ([0,2] if r == 1 else [0]):
                B, q = M+r+j*a, Q+r
                first = a*b-B-q-r*(L-3)-m
                assert first >= B >= q >= r+1
            print(h,r,*(f"{v:.7g}" for v in
                        (N/n,m/L,D/a,(M*Q)/N**3,a/Q)))


if __name__ == "__main__":
    finite()
    sizes()
