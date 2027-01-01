"""Check rational marginal data, degree conditions and numerical margins."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, gcd


def atoms(n, r):
    c = [1+F(i+1,n) for i in range(n)]
    for i in range(n):
        w2 = 1-(1+F(r-3,r)*c[i]**2+F(3,r)*c[i-1]**2)/10000
        for l, coeff in [(0,w2), (3,c[i]**2/10000), (7,F(1,10000))]:
            x = [0]*n
            x[i] = r-l
            x[(i+1)%n] = l
            yield tuple(x), coeff/n


def moments():
    content = marginal = assignments = 0
    for n, r in product(range(2, 14), (17, 18, 22, 35, 99, 200)):
        f = dict(atoms(n, r))
        assert len(f) == 3*n and sum(f.values()) == 1 and min(f.values()) > 0
        for x, y in combinations(f, 2):
            assert sum(abs(a-b) for a, b in zip(x, y)) >= 6
            content += 1
        for i in range(n):
            assert sum(x[i]*c for x,c in f.items()) == F(r,n)
            for j in range(i, n):
                z = sum(c*(comb(x[i], 2) if i==j else x[i]*x[j])
                        for x,c in f.items())/comb(r, 2)
                assert z >= F(99,100*n) if i==j else z <= F(1,100*n)
                marginal += 1
        # Each mixed term with secondary exponent 3 tags the primary
        # coordinate. A permutation preserving the mass function is trivial.
        if n <= 6:
            for p in permutations(range(n)):
                changed = any(c != f.get(tuple(x[i] for i in p), 0)
                              for x, c in f.items() if 3 in x)
                assert changed == (p != tuple(range(n)))
                assignments += 1
        for e in range(r):
            assert (3*e % r == 7*e % r == 0) == (e==0)
    print("Separated content pairs", content)
    print("Two-letter marginals", marginal)
    print("Permutations tested", assignments)


def precision():
    # Check the sufficient inequalities at the lower endpoint B. All the
    # controls are monotone after dividing the powers as in Section 3.
    count = 0
    for n, r in product([*range(2, 80), 10**4, 10**9],
                        [17,18,19,32,128,10**4,10**9]):
        t = 16*(n+r)
        assert (20000*r)**2*max(n,r*r)*n**7*10000 < t**12
        assert 400*n*r < t**4
        assert 400*n**3 < r*t**12
        assert 9*r*n <= t**16
        assert 2+12*n*n*t*t < t**4
        count += 1
    print("Bounds at the degree endpoint", count)


def degrees():
    count = 0
    for n, r in product(range(2, 50), range(17, 50)):
        B = (16*(n+r))**16
        block = gcd(n,r)
        sub = next(j for j in range(B, B+n) if (j*r-block)%n==0)
        for l in [0, block, block*3, block*n, block*n*n]:
            d0 = (B+n)*(1+l)
            d = next(j for j in range(d0,d0+n) if (r*j-l)%n==0)
            left = d-sub*(l//block)
            assert left >= B and left*r % n == 0
            assert (r*d-l)//n == r*left//n+((r*sub-block)//n)*(l//block)
            count += 1
    print("Tensor block residues", count)


if __name__ == "__main__":
    moments()
    precision()
    degrees()
