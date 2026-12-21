"""Exact tests of the energy certificate, rectangle shift and paired comparison."""
from fractions import Fraction as Q
from itertools import product
from math import prod

assert __debug__


def energy():
    cases = 0
    for weights in ((2,), (3, 4), (2, 4, 5), (4, 4, 4)):
        # Build a feasible problem from its active multipliers.
        points = list(product(*(range(10//w+1) for w in weights)))
        raw = {a: max(0, 9-sum(i*w for i, w in zip(a, weights))) for a in points}
        scale = 2*sum(raw.values())
        gamma = Q(1, 2)
        y = {a: Q(count, scale) for a, count in raw.items()}
        w = [Q(wi, scale) for wi in weights]
        A = Q(9, scale)
        costs = {a: sum(i*wi for i, wi in zip(a, w)) for a in points}
        assert sum(y.values()) == gamma and max(y.values()) == A < gamma
        for first, last in product([a for a in points if y[a]], points):
            z = y.copy()
            z[last] += z[first]/3
            z[first] -= y[first]/2
            diff = sum(z[a]**2-y[a]**2 for a in points)/2
            rhs = (A*(sum(z.values())-gamma)
                   +sum((y[a]-z[a])*costs[a] for a in points)
                   +sum((z[a]-y[a])**2 for a in points)/2
                   +sum(max(0, costs[a]-A)*z[a] for a in points))
            assert diff == rhs
            cases += 1
        for eps in (Q(1, 100), Q(1, 10)):
            old = sum(v*v for v in y.values())
            assert (1-eps)**2*old+(gamma*eps)**2 < old
            assert max((1-eps)*A, gamma*eps) < A
    print("energy identities", cases)


def size(shape):
    return sum(shape)


def maximum(shape, degree):
    return sum(v*(degree-2*i) for i, v in enumerate(shape))


def shifts():
    tests = 0
    for a, j, g in product((64, 97, 150), (3, 5, 7, 9), (1, 2, 3)):
        b = a+g
        for run in (1, 2, 3):
            # Each list includes groups (1,0), (0,1), (2,0), (1,1).
            # Keep all but the deficit singleton unchanged.
            labels = {(1, 0): (4,)+(1,)*(a//8),
                      (0, 1): (run,)*j, (2, 0): (run, 2, 1) if run > 1 else (1, 1, 1),
                      (1, 1): (run, 1)}
            G = a-sum(map(size, labels.values()))
            Gt = G-(j-1)*g
            if min(Gt, a-j+1-Gt, G, b-j+1-G) <= 0:
                continue

            def top(f, unoccupied):
                return maximum((1,)*unoccupied, f-j)+sum(
                    maximum(s, f-j-i+l) for (i, l), s in labels.items())
            old = top(b, G)
            labels[0, 1] = tuple(i+g for i in labels[0, 1])
            assert Gt+sum(map(size, labels.values())) == b
            assert top(a, Gt)-old == (j-1)*g*(2*Gt+(j-1)*g-1-j)
            tests += 1
    print("nonsingleton maximum shifts", tests)


def pairs():
    cases = 0
    for q, a, g, d in product((Q(1, 3), Q(6, 7)), (12, 40), (1, 4), (1, 3, 5)):
        b = a+g
        for D in (0, 1, a//4):
            G = a-D-d
            if G <= 0:
                continue
            lengths = [D+d+1+i for i in range(d)]

            def gauss(m, n):
                return prod((1-q**(m-i))/(1-q**(i+1)) for i in range(n))

            source = gauss(b, G)*gauss(b+D, D)*prod(1-q**(u+g) for u in lengths)
            target = gauss(a, G)*gauss(b+D, D+g)*prod(1-q**u for u in lengths)
            ratio = prod(1-q**(D+i)*(1-q**g)/(1-q**(D+i+g))*
                         (1-q**(u-D-i))/(1-q**u) for i, u in enumerate(lengths, 1))
            assert 0 < ratio == source/target < 1
            cases += 1
    print("paired product ratios", cases)


if __name__ == "__main__":
    energy()
    shifts()
    pairs()
