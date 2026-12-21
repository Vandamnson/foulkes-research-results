"""Exact comparisons for (8)-(11), complement symmetry and clipping."""
from fractions import Fraction as F
from random import Random

from omission import score, shifted


def variance(a):
    n = len(a)
    quad = sum(x*x for x in a)-F(sum(a)**2, n)
    lin = sum((n-2*i-1)*x for i, x in enumerate(a))
    return (quad+lin)/(n*n-1)


def gaps(a):
    n = len(a)
    return [F(a[i]-a[-1-i], n) for i in range(n//2)]


def audit(a, q0, Q, A, f0, B):
    n = len(a)
    ac = tuple(a[0]-x for x in reversed(a))
    ap = (a[0]+12345,)+a[1:-1]+(a[-1]-33333,)
    x, xc, xp = map(shifted, (a, ac, ap))
    q = 0
    for k in range(q0, min(Q, n//A)+1):
        num = score(x, k, f0, False)
        assert num == score(xc, k, f0, False) == score(xp, k, f0, False)
        value = k**(k*k)*num
        if not q or value**(q*q) > winner**(k*k):
            q, winner = k, value
    scale = 1+F(a[0]-a[-1], n)
    assert winner <= (q*scale)**(q*q)
    G = gaps(a)
    for i, g in enumerate(G[:Q], 1):
        if i > q:
            z = min(i-1, n//A)
            assert z >= q0 and A*z >= i
            assert (z*g/f0)**(q*q) <= winner
        assert g <= A*f0*scale*min(F(1), F(q, i))
    v = variance(a)
    u = sum(g*g+g for g in G)
    assert v <= 2*u and u <= 2*v
    # Project onto integer points in the interval at the specified radius.
    lo = (sum(a)+n-1)//n-n*B
    hi = sum(a)//n+n*B
    ref = tuple(max(lo, min(hi, x)) for x in a)
    t = sum(x != y for x, y in zip(a, ref))
    assert t*B**2 <= v and variance(ref) <= v
    at = list(ref)
    changes = 0
    for sign, seq in ((1, range(n)), (-1, reversed(range(n)))):
        for i in seq:
            if sign*(a[i]-at[i]) > 0:
                at[i] = a[i]
                changes += 1
                assert (not i or at[i-1] >= at[i]) and (i+1 == n or at[i] >= at[i+1])
    assert changes == t and tuple(at) == a
    Gref = gaps(ref)
    assert all(G[i] <= Gref[i-t] for i in range(t, n//2))
    assert sum(g*g+g for g in G[t:]) <= 2*variance(ref)
    return q, t, winner > q**(q*q)


if __name__ == "__main__":
    rng = Random(71823)
    wins = set()
    checks = clipped = active = internal = 0
    for n in range(13, 55):
        for _ in range(25):
            A, f0, Q, B = rng.randint(4, 6), rng.randint(4, 6), rng.randint(4, 7), rng.randint(2, 15)
            q0 = rng.randint(1, min(n//A, 3))
            a = [rng.randrange(2*n) for _ in range(n)]
            for i in range(rng.randint(0, 9)):
                a[i] += n*rng.randrange(1, 80)
            a = tuple(sorted(a, reverse=True))
            q, t, seen = audit(a, q0, Q, A, f0, B)
            active += seen
            clipped += t > 0
            internal += q0 < q < min(Q, n//A)
            wins.add(q)
            checks += 1
    assert active and internal and clipped
    print("Rows, active maxima, interior maxima, nontrivial clippings:",
          checks, active, internal, clipped)
    print("Maximizing indices:", sorted(wins))
