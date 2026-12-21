"""Exact tests of the moving center, the dimension ratio and both pole crossings."""
from itertools import combinations_with_replacement
from fractions import Fraction as Q
from math import comb, factorial, prod
from pathlib import Path
import sys

assert __debug__
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"column-profile"))
from transposed import series, read


def hook_inverse(shape):
    return Q(1, prod(m-j+sum(y>j for y in shape[i+1:])
                     for i,m in enumerate(shape) for j in range(m)))


def dimensions():
    tests = 0
    for c in range(1,9):
        for v in combinations_with_replacement(range(5),c):
            x = v[::-1]
            a = 19
            base = hook_inverse(x)
            for g in (1,2,4):
                actual = base/hook_inverse(tuple(t+g for t in x))/a**(g*c)
                direct = Q(prod(x[i]+c-i-1+l for i in range(c) for l in range(1,g+1)),
                           a**(g*c))
                upper = Q(sum(x)+c*(c+g),a*c)**(c*g)
                assert 0 < actual == direct <= upper
                tests += 1
    print("determinant ratios", tests)


def outside():
    checks = positive = 0
    for n,f in ((4,5),(5,4),(5,5),(6,4),(7,5)):
        inner = series(n,f,1,1,(n-2,n-2))
        for which in ((1,),(0,1)):
            other = series(n,f,1,1,(n+1,n+1),which)
            for p in range(n-1):
                for d in range(n-1-p):
                    for b in range(1, (n*f-2-(n-2+p-d))//2+1):
                        ans = read(inner,b,(p,),(d,))
                        assert ans >= 0 and ans == read(other,b,(p,),(d,))
                        positive += ans > 0
                        checks += 1
    assert checks and positive
    print("outer Laurent coefficients, positive", checks, positive)


def widths():
    cases = shallow = 0
    for j in (3,5,9,17,33,65,129,257):
        for a in (j*j, 4*j*j+1, j**3):
            for g in (1,2,4,j//2):
                for excess in (0, j-2, j-1, j, 2*j, a//9):
                    for deficit in (0,1,j//2,a//10):
                        N = excess+deficit+j*g
                        if N > a-5:
                            continue
                        b = a+g
                        Hs = excess+deficit+g-j+1
                        Ht = N+1-g-j
                        if Hs < 0:
                            continue
                        assert 4*Ht >= N and Ht-Hs == (j-2)*g
                        if 8*Hs < N:
                            assert 8*j*g >= N
                            shallow += 1
                        # All changes from width j have size one on the
                        # a-side. There are g additional deficits of size j.
                        for k in sorted(set((0,min(Hs,2),Hs//3))):
                            R = a-excess-deficit+k
                            r = b-N+k
                            # The correction for a shared occupied list cancels.
                            Source = a*(b-j)-R*(R-1)-excess+deficit
                            Target = b*(a-j)-r*(r-1)-excess+deficit+j*g-2*g*comb(j,2)
                            assert Target-Source == (j-1)*g*(2*r+(j-1)*g-1-j)
                            cases += 1
    assert shallow
    print("increasing width shifts, profiles with shallow source holes",cases,shallow)


if __name__ == "__main__":
    dimensions()
    outside()
    widths()
