"""Balanced and ordinary Gelfand–Tsetlin restrictions with exact weights."""
from fractions import Fraction as Fr
from functools import cache
from itertools import combinations, product
from math import comb, prod


def parts(n, length, ceiling):
    if not length:
        if not n:
            yield ()
        return
    for u in range((n+length-1)//length, min(n, ceiling)+1):
        for rest in parts(n-u, length-1, u):
            yield (u,) + rest


@cache
def children(a):
    return tuple(product(*(range(y, x+1) for x, y in zip(a, a[1:]))))


@cache
def dimension(a):
    z = prod((Fr(a[i]-a[j]+j-i, j-i)
              for i, j in combinations(range(len(a)), 2)), start=Fr(1))
    assert z.denominator == 1
    return int(z)


@cache
def weight(a, d):
    if len(a) == 1:
        return int(a == (d,))
    return sum(weight(beta, d) for beta in children(a)
               if sum(beta) == (len(a)-1)*d)


def minor(a, d):
    return Fr(sum((a[i]+1)*a[j] for i, j in combinations(range(len(a)), 2)),
              comb(len(a), 2)*d*d)


def spread(a, q, F):
    n = len(a)
    x = [v+n-1-i for i, v in enumerate(a)]
    return Fr(prod(max(n*F, u-v+1+2*n)
                   for u in x[:q] for v in x[-q:]), (n*F)**(q*q))


def check():
    labels = steps = moments = active = reflected = lifts = 0
    for n in range(3, 11):
        for size in range(n, 21, n):
            d = size//n
            for a in parts(size, n, size):
                labels += 1
                ordered = dimension(a)
                balanced = weight(a, d)
                assert sum(dimension(b) for b in children(a)) == ordered
                assert 1 <= balanced <= dimension(a[1:]) <= ordered
                Z = minor(a, d)
                square = Fr(sum(x*x for x in a), size*size)
                assert abs(Z-(1-square)) <= Fr(2, n)+Fr(2, d)
                total = Fr(0)
                for b in children(a):
                    if sum(b) != (n-1)*d:
                        continue
                    steps += 1
                    assert b[0] == (n-1)*d-sum(b[1:])
                    assert b[1:] in children(a[1:])
                    low = minor(b, d)
                    assert abs(low-Z)*n <= 16
                    total += weight(b, d)*low
                assert total == balanced*Z
                for q in range(1, min(4, (n-2)//2)+1):
                    x = spread(a, q, 4)
                    y = spread(a[1:], q, 4)
                    assert x >= y*Fr(n-1, n)**(q*q)
                    lifts += 1
                    active += y > 1
                # Iterate the conditional moment on full paths at exponent g=q.
                # The step ratio comes from the determinant product in Three (6).
                for q in range(1, 3):
                    lengths = [n-1] + ([n-2] if n >= 6 else [])
                    for l in lengths:
                        if l < 4*q:
                            continue
                        path = {a: 1}
                        budget = Fr(1)
                        for j in range(n, l, -1):
                            following = {}
                            for u, count in path.items():
                                for b in children(u):
                                    following[b] = following.get(b, 0)+count
                            path = following
                            M = j-1-2*q
                            factor = Fr(j-1, j)*(1+Fr(1, 4*(j-1)))
                            budget *= (factor**(2*q*q) *
                                       Fr(M+1, M-2*q+1)**q)
                        mass = sum(c*dimension(b) for b, c in path.items())
                        assert mass == ordered
                        x = spread(a, q, 4)
                        ratio = sum((c*dimension(b)*x/spread(b, q, 4)
                                     for b, c in path.items()), Fr(0))/ordered
                        assert ratio**2 <= budget
                        moments += 1
                        reflected += q == 2
    assert active and reflected
    print("Balanced labels, second-minor identities, balanced steps:",
          labels, labels, steps)
    print("Tail restoration inequalities, nonconstant tail scores:", lifts, active)
    print("Ordinary path moment bounds, including q = 2:", moments, reflected)


if __name__ == "__main__":
    check()
