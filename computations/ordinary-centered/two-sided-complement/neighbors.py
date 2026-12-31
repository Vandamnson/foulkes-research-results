"""Finite checks of both Pieri comparisons, variance and parameter bounds."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
from math import comb
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "shifted-matrix"))
from coupling import (compositions, partitions, mul, schur, dim, reduced,
                      drop, irreducibles, transport)


def check_edges():
    tests = Counter()
    for s in range(2, 5):
        U = tuple(compositions(1, s))
        for sign in (-1, 1):
            E = tuple(compositions(s+sign, s))
            op = Counter({tuple(sign*x for x in wt): 1 for wt in U})
            for j in range(1, 4):
                if len(E) <= j:
                    continue
                for full in partitions(j, j):
                    nu = reduced(full)
                    right = schur(nu, E)
                    assert sum(right.values()) == dim(nu, len(E))
                    assert sum(dim(mu, len(E)) for mu in drop(nu)) * (len(E)-j) <= j*sum(right.values())
                    for mu in drop(nu):
                        for extra in [0, 1, s+2]:
                            C = Counter({wt: 1 for wt in compositions(extra, s)})
                            mid = mul(schur(mu, E), C)
                            a = irreducibles(mid, s)
                            left = irreducibles(mul(op, mid), s)
                            target = irreducibles(mul(right, C), s)
                            transport(a, left, sign)
                            transport(a, target, s+sign)
                            tests[sign] += 1
    print("Pieri edge pairs, minus and plus", tests[-1], tests[1])


def check_variance():
    total = above = 0
    for s, u, j in product((2,3,4), (1,2,3), range(1, 7)):
        if s==4 and j>4 and u==3:
            continue
        E = tuple(compositions(j, s))
        n = len(E)
        for shape in partitions(u, u):
            shape = reduced(shape)
            if len(shape)>n:
                continue
            c = schur(shape, E)
            # Traceless diagonal (1,-1,0,...) divided by sqrt(2).
            v = Q(sum(a*(wt[0]-wt[1])**2 for wt, a in c.items()),2*sum(c.values()))
            assert v <= 2*(u+Q(u*u,n))*Q(j*(j+s),s*(s+1))
            data = irreducibles(c, s)
            def cas(w):
                return sum(a*(a+s+1-2*i) for i,a in enumerate(w,1))-Q(sum(w)**2,s)
            assert sum(a*cas(w) for w,a in data.items()) == v*(s*s-1)*sum(c.values())
            total += 1
            above += int(j>s)
    print("variance comparisons, including degrees above s",total,above)


def constants():
    assert Q(98,100)*(1-Q(13**2,400))>Q(1,2)
    assert (Q(1,13)+Q(1,64)+Q(1,1024))**2 < Q(80,41)*(Q(1,12)-Q(1,64))**2
    assert 9*(Q(1,64)+Q(1,2**20))<Q(1,4)
    for s in range(40, 2001):
        D0 = 2**26*s**3
        assert Q(5*s*s, 64*D0)+Q(10,64**2) <= Q(1,400)
        assert 1+Q((s+2)**2*(s+1),2*s) <= (s+1)**2
    print("near displacement and variance constants through s = 2000")


def families():
    count = 0
    for s in range(60, 241):
        t = s-1
        m = comb(2*s-1,s)
        m0 = comb(2*t-1,t)
        for parity in range(2):
            a = 2**40*s**4 + (parity+s)%2
            b = a+1
            q = a+s
            j = a//(2**22*s)
            assert q%2==parity and j>0
            assert a-2*t-3*j>a//2
            assert 2*j*64*s <= m and 2*j*64*t <= m0
            assert 2*j*2**20*s<=b and 2*j*2**20*t<=a
            assert 100*b<=26*m and 100*a<=26*m0
            assert a*t==q*a-a*b
            count += 1
    print("nonzero-source family parameters",count)


if __name__ == "__main__":
    constants()
    families()
    check_variance()
    check_edges()
