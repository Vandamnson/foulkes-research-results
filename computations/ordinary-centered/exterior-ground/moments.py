"""Two independent checks of the moment identities in Sections 2 and 3."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import comb, prod
from sympy import Matrix


def compositions(j):
    r = comb(2*j-1, j)
    def shift(l):
        return Q(comb(2*j-l-1, j-1),r) if l <= j else Q(0)

    k2, k3, k4 = (sum(l**m * shift(l) for l in range(1,j+1)) for m in [1,2,3])
    k22 = sum(l*t*shift(l+t) for l in range(1,j) for t in range(1,j))
    assert k2 == Q(2*j,j+1) and k3 <= 30 and k4+3*k22 <= 330
    assert all(shift(l) <= Q(2,3)**l for l in range(1,j+1))
    words = list(combinations_with_replacement(range(j), j))
    assert len(words) == r
    for data in [range(j), [i*i+(-1)**i for i in range(j)], [4]+[-2]*(j-1)]:
        x = [j*v-sum(data) for v in data]
        t = [sum(x[i] for i in word) for word in words]
        p2, p3, p4 = (sum(v**m for v in x) for m in (2,3,4))
        u = k2*p2
        v = k3*p3
        w = k4*p4 + 3*k22*p2**2
        for shift_by in [-1,0,3]:
            z = j*shift_by
            m2 = u + z*z
            m3 = v + 3*z*u + z**3
            m4 = w + 4*z*v + 6*z*z*u + z**4
            assert m4 <= 4000*m2**2
            assert [sum((a+z)**k for a in t) for k in range(1,5)] == [
                z*r, m2*r, m3*r, m4*r]
    return r, k3


def gaussian(j):
    # Squaring the determinant of monomials and integrating each coordinate
    # gives j! times the Hankel determinant. Two differentiations insert p3^2.
    def mu(m):
        return 0 if m%2 else prod(range(1,m,2))
    def hankel(k):
        return Matrix(j, j, lambda i,l: mu(int(i+l+k)))
    a = hankel(0)
    assert a.det() == prod(prod(range(1,i+1)) for i in range(j))
    b = a.inv()*hankel(3)
    c = a.inv()*hankel(6)
    value = c.trace()- (b*b).trace() + b.trace()**2
    assert value == 12*j**3+3*j
    assert (a.inv()*hankel(2)).trace() == j*j
    assert (a.inv()*hankel(4)).trace() == 2*j**3+j
    return value


if __name__ == "__main__":
    print("j   compositions    cubic coefficient    Gaussian E[p3^2]")
    for d in range(2,11):
        n, k = compositions(d)
        print(d,n,k,gaussian(d))
    for d in range(11,21):
        gaussian(d)
    print("Hankel determinant tests through dimension 20 passed.")
