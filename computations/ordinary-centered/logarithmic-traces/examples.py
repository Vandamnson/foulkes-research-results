"""Exact variance and padding arithmetic, and independent small plethysm tests."""
from collections import Counter
from fractions import Fraction as Q
from math import comb, isqrt, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent / 'balanced-flags'))
from check import pts, info, dim, cycle, z, ordered

assert __debug__


def shape_checks():
    count = nonrect = 0
    for a in range(2,7):
        for b in range(a+1, min(10,30//a+1)):
            for lam in pts(a*b,a*b,a):
                top = lam+(0,)*(b-a)
                d,_,_,v = info(top)
                tail = top[1:]
                r = b-1
                xi,_,_,x = info(tail)
                G = d-xi
                assert G == Q(lam[0]-a,r)
                assert (b*b-1)*v == (r*r-1)*x + b*r*(G*G+G)
                assert (b*b-1)*v-(a*a-1)*info(lam)[3] == 2*(b-a)*a*b
                ratio = Q(dim(top),dim(lam))
                assert ratio == prod(1+Q(lam[i-1],j-i)
                        for j in range(a+1,b+1) for i in range(1,a+1))
                if b == a+1 and lam == (b,)*a:
                    assert v == Q(2*(a+1),a+2)
                else:
                    nonrect += 1
                count += 1
    print('First-row splitting, endpoint variance and dimension ratios:',count,'labels')


def window_family():
    count = 0
    for a in range(8,101):
        m = isqrt(a)
        for t in range(2, min(a-2*m, 2*m)+1):
            rho = (2*a,)*m+(a,)*(a-2*m-t)+(0,)*(m+t)
            lam = (a*(t+1),)+rho
            assert len(lam) == a+1 and sum(lam) == a*(a+1)
            # Compute centered sums independently using linear coefficients.
            ell = sum((i-(a-t))**2 for i in rho)
            R = sum((a-1-2*i)*r for i,r in enumerate(rho))
            assert ell+R == 2*a*a*(2*m+t)-2*a*(m*m+m*t+t*t)
            assert a+1-Q(sum(rho),a-1) == Q(a*t-1,a-1)
            for data, ref in [(lam[:-1],comb(2*a,a)),(rho[:-1],comb(2*a-1,a))]:
                k = len(data)
                reference = prod(1+Q(a,k-i) for i in range(k))
                assert reference == ref
                ratio = prod(1+Q(y,k-i) for i,y in enumerate(data))
                rel = prod(Q(k-i+y,k-i+a) for i,y in enumerate(data) if y != a)
                assert ratio == ref*rel
            count += 1
    print('Adjacent family formulas:',count,'cases')


def multiplicity(n,d):
    out = Counter()
    for t in pts(n,n,n):
        cls = tuple(k for k in t if k)
        for lam, trace in cycle(n,d,cls).items():
            out[lam] += Q(trace,z(cls))
    assert all(u.denominator==1 and u>=0 for u in out.values())
    cycle.cache_clear()
    return out


def exact():
    for a,b in [(2,5),(3,6),(4,5),(4,6)]:
        S = multiplicity(a,b)
        T = multiplicity(b,a)
        total = positive = strict = 0
        for lam in pts(a*b,a*b,a):
            padded = lam+(0,)*(b-a)
            x,y = S[lam],T[padded]
            assert 0 <= x <= y <= ordered(padded,a)
            assert x <= ordered(lam,b)
            total += 1
            positive += x>0
            strict += x<y
        print('Ordinary',a,b,'labels',total,'positive sources',positive,'strict',strict)
        ordered.cache_clear()


if __name__ == '__main__':
    shape_checks()
    window_family()
    exact()

