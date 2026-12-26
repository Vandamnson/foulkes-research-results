"""Finite-order exclusions and pure-power moment identities."""
from itertools import combinations_with_replacement as multi
from fractions import Fraction as Q
from collections import Counter
from math import comb


def loss(values,d,order):
    hist = Counter(sum(w)%order for w in multi(values,d))
    return sum(hist.values())-max(hist.values())


def test(f):
    count = 0
    for order in range(2,10):
        for x in multi(range(order),f):
            if x[0]==x[-1]:
                continue
            D = f*f-sum(a*a for a in Counter(x).values())
            b2,b3 = (loss(x,d,order) for d in (2,3))
            assert 2*b2>=D and 6*b3>f*D
            assert b2+b3>D
            if f>=5:
                assert b3>=D
            count += 1
    return count


def moments(f):
    tests = 0
    for denominator in range(4,40):
        for n in range(denominator//2+1,denominator):
            X = Q(n,denominator)
            s2,s3 = 1-X,2*X-1
            tr = 4*X-1
            assert tr==2*s2+3*s3
            M = [Q(i)*tr/comb(f+1,2) for i in range(1,f+1)]
            squares = [s2*x/tr for x in M]
            cubes = [s3*x/tr for x in M]
            assert min(squares+cubes)>0
            assert sum(squares)==s2 and sum(cubes)==s3
            assert [2*y+3*z for y,z in zip(squares,cubes)]==M
            tests += 1
    return tests


if __name__ == "__main__":
    for f in range(2,7):
        print("f",f,"finite-order counts",test(f),"moment tests",moments(f))
    for f in range(5,101):
        for e in range(1,f):
            # Cubic estimate at the upper endpoints.
            B3 = comb(f-1,2)+f
            assert max(B3,(e*f*(f+3)+5)//6)>=e*(2*f-e-1)
    print("cubic class dimension estimates through f=100")
