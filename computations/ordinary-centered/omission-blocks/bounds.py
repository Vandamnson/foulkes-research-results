"""Integer tests of the bounds in (9), (13) and (16)."""
from math import comb

assert __debug__


def run():
    profiles = 0
    for w in range(1, 101):
        k = max(20, 5*w+1)
        for h in range(6):
            e_max = h*(w-1)
            if h >= 3:
                e_max = min(e_max, 5)
            for e in range(h, e_max+1):
                l = k-h-e
                assert l >= 10 and l >= h+4 and l >= k-max(2*w, 10)
                if e >= 1:
                    # Use delta=1, the larger upper bound.
                    assert ((w-1)*(l+w)*(h*(l-2)+(e-1)*l)
                            <= 3*w*w*l*(l-2))
                profiles += 1
    pairs = 0
    for l in range(2, 100):
        for m in range(1, 72):
            assert (l+m)*l <= 2*comb(m+l, l-1)
            pairs += 1
    families = 0
    for w in range(2, 201, 2):
        b = 16*w
        a = b-1
        n, m = 8*w+7, 8*w-9
        assert n+m+1 == a and n*(b+w)+m*(b-w) == a*b
        assert b-w > 8*w and b-w >= 20 and b > 8*w
        assert n*w > b/2
        families += 1
    print("profiles at first allowed k", profiles, "compression bounds", pairs,
          "even-shape examples", families)


run()
