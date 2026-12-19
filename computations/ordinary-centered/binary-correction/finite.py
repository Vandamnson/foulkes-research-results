"""Direct finite mixed extraction and separate balanced monomial counts.

Specialize to e=0 and one row in each smaller partition. Each packed
coefficient counts a multiset of at most h+v generators from the list.
"""
from itertools import product
from math import comb
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"binary-stability"))
from orbits import test
assert __debug__


def modes(d, h, v, stable):
    for s, t in product(range(h+1), range(v+1)):
        if not s+t:
            continue
        m = d+t-s
        for p in (range(m+1) if d == 2 else ([m] if m >= 0 else [])):
            if stable:
                if (s,t) == (1,0):
                    continue
                if (s,t) in ((1,1),(0,1)) and (d == 1 or p not in (0,m)):
                    continue
            yield s, t, p


def table(d, h, v, stable):
    w = h+v
    seq = list(modes(d,h,v,stable))
    bits = comb(len(seq)+w, w).bit_length()
    # Index by Z degree, X degree and number of non-ground sites.
    # Pack polynomial coefficients for the first core exponent.
    f = [[[0]*(w+1) for _ in range(v+1)] for _ in range(h+1)]
    f[0][0][0] = 1
    for s,t,p in seq:
        shift = p*bits if d == 2 else 0
        for a in range(s,h+1):
            for b in range(t,v+1):
                prev = f[a-s][b-t]
                out = f[a][b]
                for k in range(a+b-s-t+1):
                    if prev[k]:
                        out[k+1] += prev[k] << shift
    return f, bits


def finite(d, h, v, b):
    # Mixed contraction and positive Weyl factors in (site,Z,X,first core)
    # coordinates. Site is implicit and these factors use none.
    assert v-h == 2
    c, n = b+1, b-2+d
    raw, bits = table(d,h,v,False)
    mask = (1 << bits)-1
    # First three: 1-ZX, 1-Z/x_1, 1-X x_1. For D=2 add
    # 1-Z/x_2, 1-X x_2, 1-x_2/x_1.
    factors = [(1,1,0),(1,0,-1),(0,1,1)]
    if d == 2:
        factors.extend([(1,0,0),(0,1,0),(0,0,-1)])
    answer = 0
    for subset in product((0,1), repeat=len(factors)):
        s,t,u = (sum(i*j for i,j in zip(subset,row)) for row in zip(*factors))
        if s > h or t > v:
            continue
        count = 0
        for k, poly in enumerate(raw[h-s][v-t]):
            if not poly or n < k:
                continue
            if d == 1:
                count += poly
            else:
                ground = n-k
                for p in range(poly.bit_length()//bits+1):
                    a = c-p-u
                    if 0 <= a <= 2*ground:
                        ways = 1+min(a,2*ground-a)//2
                        count += ways*((poly >> (bits*p)) & mask)
        answer += (-1)**sum(subset)*count
    return answer


def limits(h, v):
    A = sum(table(1,h,v,True)[0][h][v])
    f, bits = table(2,h,v,True)
    # Balanced monomials have first exponent k+1.
    total = sum((poly >> ((k+1)*bits)) & ((1 << bits)-1)
                for k,poly in enumerate(f[h][v]))
    # Fixed monomials group the modes into swap orbits.
    fixed = [[0]*(v+1) for _ in range(h+1)]
    fixed[0][0] = 1
    for s,t,p in modes(2,h,v,True):
        other = 2+t-s-p
        if p > other:
            continue
        mult = 1 if p == other else 2
        for a in range(mult*s,h+1):
            for b in range(mult*t,v+1):
                fixed[a][b] += fixed[a-mult*s][b-mult*t]
    assert (total+fixed[h][v]) % 2 == 0
    return A, (total+fixed[h][v])//2


def sample(h, b):
    v = h+2
    s,t = [finite(d,h,v,b) for d in (1,2)]
    A,B = limits(h,v)
    return s,t,A,B


if __name__ == "__main__":
    for h,b in [(1,5),(1,7),(2,7),(3,7),(4,9)]:
        assert sample(h,b) == test(b,(h,),(h+2,), b <= 5)
    print("Five checks against mixed cycles and monomial orbits")
    for r in range(1,5):
        h,b = 4*r+9, 14*r+39
        S,T,A,B = sample(h,b)
        assert 0 < S == A <= T < B
        print(f"r={r} b={b} L={2*r} S=A={S} T={T} B={B} loss={B-T}")
