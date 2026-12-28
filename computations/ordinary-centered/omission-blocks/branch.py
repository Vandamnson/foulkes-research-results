"""Independent check of (14) by branching then Weyl alternation."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, permutations, product
from identity import parity

assert __debug__


def cas(x):
    return sum(v*(v+len(x)-1-2*i) for i, v in enumerate(x))


@cache
def strip(x, t):
    # Rational GL operators. Removing a position of weight t leaves
    # every interlacing weight with total sum(x)-t, once.
    if t > x[0] or t < x[-1]:
        return ()
    return tuple(y for y in product(*(range(b, a+1) for a, b in zip(x, x[1:])))
                 if sum(y) == sum(x)-t)


@cache
def tail(x, t):
    if not t:
        return Counter({x: 1})
    out = Counter()
    for y in strip(x, t[0]):
        out.update(tail(y, t[1:]))
    return out


def run(l, n, cap):
    signs = Counter()
    for p in permutations(range(l)):
        signs[tuple(sorted(c-i for i, c in enumerate(p)))] += parity(p)
    tests = tight = 0
    for rev in combinations_with_replacement(range(-cap, cap+1), n+l):
        omega = rev[::-1]
        if omega[n] > 0 or omega[l-1] < 0:
            continue
        P = sum(max(0, i) for i in omega)
        out = Counter()
        for t, s in signs.items():
            if s:
                for chi, m in tail(omega, t).items():
                    out[chi] += s*m
        for chi, mult in out.items():
            assert mult >= 0
            if mult:
                assert sum(omega) == sum(chi)
                value = cas(omega)-cas(chi)+l*sum(chi)
                assert value % 2 == 0 and value >= 2*l*P
                tests += 1
                tight += int(value == 2*l*P)
    assert tests >= tight > 0
    print("singletons", l, "others", n, "cap", cap, "types", tests, "equalities", tight)
    tail.cache_clear()
    strip.cache_clear()


for l, n, cap in ((1, 3, 4), (2, 3, 4), (3, 2, 5), (3, 4, 3),
                  (4, 4, 3), (5, 3, 3), (6, 2, 3)):
    run(l, n, cap)
