"""Check the scalar input counts, contraction spans and cubic test degrees."""
from itertools import combinations_with_replacement as words, combinations
from math import comb


def balanced():
    cases=0
    for d in range(1,17):
        for N in range(d+1,40):
            a = comb(N+d-1,d-1)
            order = N*a//d
            assert order*d==N*a
            # J_N^2 polarizes to two distinct lists of high inputs.
            high = 2*a
            low = 2*(order-a)
            assert high+low==2*order
            assert (N+2)*high+2*low==(d+2)*2*order
            assert d*(2*d+2)+2*d==(d+2)*(2*d)
            cases+=1
    print('balanced scalar samples',cases)


def spans():
    # Contract the marked monomials z w L^(2d) down to quadrics.
    # Axis 0 is z and axis 1 is w.
    for d in range(1,7):
        seen = set()
        for v in words(range(2,d+2),2*d):
            seen.update(combinations((0,1)+v,2))
        expected = set(words(range(d+2),2))-{(0,0),(1,1)}
        assert seen==expected
        print('dimension of L',d,'rank on enlarged quadrics',len(seen))


def counts():
    cases = 0
    for exponents in [[2]*m for m in range(21)]+[[3]]:
        e = sum(c-1 for c in exponents)
        j = max(0,6-e)
        for s in range(j,j+11):
            private = e+j-3
            assert private>=3
            # Active slots, before any balancing groups.
            z = 3+len(exponents)+s-j+private
            w = sum(exponents)+s
            assert z==w
            for d in range(1,6):
                groups = w+2
                order = 2*d*groups+w
                degree = z+w+(2*d)*(d+2)*groups+d*w
                assert degree==(d+2)*order
                support = 2*d*groups+s+len(exponents)
                assert support==order-e
                for D in (23,100):
                    a = D+order-1
                    vacant = a-support
                    assert vacant-private+j==D+2
                    assert (D+1)-vacant==2-e
                    cases+=1
    print('active mark and vacancy samples',cases)


def capacity():
    for r in range(2,31):
        u = r*(r+1)//2
        order = 3*(r+2+u)
        support = 3*(u+r+u*r)
        for tail in (0,11,100,10000):
            # At this size the n possible recipient rows, plus
            # all lower letters, cannot absorb the r donor degrees.
            min_a = (2*r*order-2*r+tail)//(r-1)+1
            a = max(2*support+r,min_a)
            assert r*(a+1-2*order)>a-r+tail
    print('capacity inequality samples passed')


balanced()
spans()
counts()
capacity()
