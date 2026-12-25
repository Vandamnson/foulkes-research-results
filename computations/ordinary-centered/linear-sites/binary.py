"""Check the polynomial invariants, degree budget and partition sizes of Section 8."""
from collections import Counter
from itertools import permutations


def derivative(poly, n, step):
    c = Counter()
    for word, a in poly.items():
        for i, x in enumerate(word):
            b = x if step < 0 else n-x
            if b:
                v = word[:i]+(x+step,)+word[i+1:]
                c[tuple(sorted(v))] += a*b
    return {i: v for i, v in c.items() if v}


def verify(n, poly):
    assert any(poly.values())
    assert all(2*sum(w) == n*len(w) for w in poly)
    for step in (-1, 1):
        assert not derivative(poly, n, step)
    print("binary degree", n, "invariant degree", len(next(iter(poly))),
          "terms", sum(x != 0 for x in poly.values()), "both derivatives zero")


verify(2, {(0, 2): 1, (1, 1): -1})
verify(4, {(0, 4): 1, (1, 3): -4, (2, 2): 3})
det = Counter()
for p in permutations(range(3)):
    sg = (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])
    det[tuple(sorted(i+x for i, x in enumerate(p)))] += sg
verify(4, det)


def check(a, g, E):
    d = g+2
    c = a+d-1
    m, rem = divmod(a+2*d-2+E, 3)
    assert rem == 0 and c % 2 and E > 0 and E % 4 == 0
    v = d+E//2
    # Inverse minors cost one, even for two or three row indices.
    cost_B = 1
    cost_A = max(1, cost_B)
    cost_C = 1+2*cost_B+cost_A
    cost = v+6*cost_B+3*cost_C+E*cost_A
    assert 3*(m-cost) == a-d-7*E//2-56
    if cost > m:
        return False
    assert 0 <= m <= a-3 and c > E
    assert m*(c+3)+(a-3-m)*c+c-E == a*(a+g)
    assert 2*v-2 == 3*m-a
    assert d % 2 == 0 or d >= 3
    return True


assert check(101, 1, 12) and not check(95, 1, 12)
count = 0
for g in range(1, 32):
    for E in range(4, 401, 4):
        start = g+2+7*E//2+56
        for a in range(start-6, start+20):
            if (a+g) % 2 or (a+2*g+2+E) % 3:
                continue
            assert check(a, g, E) == (a >= start)
            count += 1
print("budget and size tests", count)
print("a=101 g=1 E=12 first-row weight 39, cost 39")
