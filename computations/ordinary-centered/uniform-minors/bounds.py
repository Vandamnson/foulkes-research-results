"""Check the site-count inequalities at their integer endpoints."""
from itertools import product
from math import comb


def budget():
    cases = 0
    for m,K in product(range(2,13),range(1,13)):
        C = comb(m+K,m+1)
        for delta,E,H in product(range(3),range(5),range(8)):
            a = max(C+H+K*(2*E+5)+delta+m,2+m+2*E+C+H-delta+2)
            a += 1-a%2
            p = a+1-m
            g = (a-2+delta-m-2*E-C-H)//2
            assert g>=1 and p-delta>E
            assert 2*g+m+2*E+C+H<a-1+delta
            assert C+H+K*(2*E+5)<p-delta
            tmin = (p-delta-C-H+K-1)//K
            hmax = C+E+H
            d = p-delta+E
            lmin = a-hmax-(d-hmax)//2
            assert tmin>=2*E+6 and lmin>g+m
            cases += 1
    print(cases,"counts at limiting integer thresholds")


def family():
    for K in range(8,4002,2):
        C = comb(K+2,3)
        v = K*K
        b = (K+2)*v+2
        a = b-1
        rows = [(b+K,3*v),(b-2,(K-1)*v),(2,1)]
        assert all(n>0 and d%2==0 for d,n in rows)
        assert sum(n for d,n in rows)==a and sum(d*n for d,n in rows)==a*b
        g = sum(n for d,n in rows if d>=b)
        assert g==3*v and 2*g+2+C<a+1
        assert C+5*K<b-4
        if K>=10: assert 4*C<=K**3
    print("growing family, all even K from 8 to 4000")


if __name__ == "__main__":
    budget()
    family()
