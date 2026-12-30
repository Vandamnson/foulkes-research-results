"""Check the pair sizes, their inverse ambiguities and the explicit onset."""
from collections import Counter
from fractions import Fraction as F
from math import factorial
from random import Random


def sizes(a, k, j, z):
    q = a+2
    assert j+z+k == a and j+z >= 2
    l = max(2-z, 0)
    r, zz = j-l, z-2+l
    assert min(r, zz) >= 0 and r+zz+k+4 == q
    d = min(k//8, r//2)
    first = r//2+d, zz//2, min(1, l)
    second = r-first[0], zz-first[1], l-first[2]
    pair = []
    for u, v, w in (first, second):
        assert min(u, v, w) >= 0 and 2*(u+v) <= q
        T = q-u-2*v+w
        assert T <= q+1 and 8*T >= 7*k+4*j+8
        pair.append(T)
    A, B = pair
    assert A+B == 2*k+j+8
    assert B-A == 2*d-(r%2)-2*(zz%2)+second[2]-first[2]
    assert B-A <= 2*d <= B-A+4
    assert k//8 == d or 2*d <= j <= 2*d+3
    return A, B


def reverse():
    count = largest = 0
    for a in range(2, 184):
        old = Counter()
        for k in range(a-1):
            for j in range(a-k+1):
                old[sizes(a, k, j, a-k-j)] += 1
                count += 1
        largest = max(largest, max(old.values()))
    assert largest <= 30
    print('small splits', count, 'maximum reverse count', largest)
    rng = Random(8000009)
    for _ in range(12000):
        a = rng.randrange(2**85, 2**128)
        k = rng.randint(0, a-2)
        j = rng.choice([0, 1, a-k-1, a-k, rng.randint(0, a-k)])
        sizes(a, k, j, a-k-j)
    print('large splits', 12000)


def onset():
    a = 2**85
    eps = F('1.001')
    L = 86*F('.694')
    assert sum(F('.694')**i/factorial(i) for i in range(7)) > 2
    assert 1002*a > 1000**3
    assert (4*48500*eps**2)**3*1002**2*L**2 < F('.88')**3*a
    assert 10*1201 < 4*48500
    assert (1002*a)**2 > (48500*1003)**3*L
    x = F('.98')
    assert x*F('6.7')**2 > 30*F('1.04')**4
    assert x*F('6.7') > F('1.02')**2
    assert x*12**2 > 4*30*F('1.04')**4
    assert x*12 > 4*F('1.02')**2
    for n in list(range(10, 2001))+[2**p for p in range(12, 131)]:
        c = n*n
        D = c-n
        assert (D-n)*(2*c+2-2*n) >= c*(n+1)*(n+2)
        if n < 100:
            continue
        F0 = (70*c)//8-2*c-2*n-6
        assert 10*F0 >= 67*c
        assert 15*c+1-2*c-2*n-6 >= 12*c
        assert (D-n)*F0**2 >= 30*D*(n+1)*(n+2)*(n+3)*(n+4)
    print('onset, normalized bounds and both count tests passed')

def choices():
    rng = Random(132211)
    tests = collisions = shifts = 0
    for _ in range(1000):
        c = rng.randint(2, 19)
        P = rng.randint(0, (c-1)//2)
        D = c-P
        a = 13*c+rng.randrange(30)
        q = a+2
        k = rng.randint(8*c, a-2)
        j = rng.randint(0, a-k)
        A, B = sizes(a, k, j, a-k-j)
        alpha = tuple(sorted(rng.choice([q, q-1, rng.randint(c+1, q)])
                             for _ in range(rng.randint(0, P))))
        usable = [q-t for t in range(1, D+1) if q-t+1 not in alpha]
        assert len(usable) >= D-P
        for u in usable:
            old = [v-(v > u) for v in alpha]
            delta = sum(v > u for v in alpha)
            assert tuple(v+(v > u) for v in old) == alpha
            assert len(set(old)) == len(set(alpha))
            fresh = []
            for T, shift in ((A, delta), (B, 0)):
                valid = []
                for x in range(c+1, T-c):
                    X, y = x+shift, T-x
                    assert c < min(X, y) and max(X, y) <= u
                    if X == y or X in old+fresh or y in old+fresh:
                        collisions += 1
                        continue
                    valid.append((X, y))
                assert len(valid) >= T-2*c-2*P-2-2*len(fresh)
                fresh.extend(rng.choice(valid))
            X, y, x2, y2 = fresh
            beta = old+fresh
            assert len(set(fresh)) == 4 and max(beta) < q
            assert sum(beta) == sum(alpha)+A+B
            assert (X-sum(v > u for v in beta)+y, x2+y2) == (A, B)
            tests += 1
            shifts += int(delta > 0)
    print('sampled cuts', tests, 'nonzero shifts', shifts, 'rejected pairs', collisions)


if __name__ == '__main__':
    assert __debug__
    onset()
    reverse()
    choices()
