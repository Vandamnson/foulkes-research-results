"""Two explicit source families. Test slot assignment on a real Vandermonde list."""
from itertools import combinations


def sample(u, k):
    a = 20*u-3
    b = a+1
    c = b+2
    z, h = 8*u, (20-4*k)*u+3
    m = a-h
    assert m >= 151
    lam = (c+2,)*h+(c,)*(a-4-h)+(z,)*k+(0,)*(4-k)
    assert len(lam) == a and sum(lam) == a*b
    assert lam == tuple(sorted(lam, reverse=True))
    assert sum(max(c+1-x, 0) for x in lam[:-4]) == 4*k*u-10
    assert (5-k)*z > 3*(b-h)
    full = [[] for _ in range(6*u)]
    caps = [0]*a
    def check_det(block, power):
        # The initial subdeterminants on (1,t,t^2,t^3) are Vandermondes.
        prod = 1
        for i, j in combinations(block, 2):
            prod *= j-i
        assert prod**power > 0
        for i in block:
            caps[i] += power
    r = 4-k
    start = 2*u*r
    for i in range(0, start, r):
        check_det(range(i, i+r), 4)
    j = 0
    for i in range(start, a):
        for _ in range(2 if i < h else 1):
            full[j % len(full)].append(i)
            j += 1
    for block in full:
        assert len(block) == 4
        check_det(block, 2)
    assert caps == [4]*h+[2]*m
    assert [2*len(full)+z*int(i < r) for i in range(4)] == [c]*r+[c-z]*k
    return a, b, h, m


if __name__ == "__main__":
    for k in (1, 2):
        for u in range(40, 141):
            vals = sample(u, k)
            if u in (40, 140):
                print("bottom rows", k, "u", u, "a b pairs empties", *vals)
    print("site assignment and nonzero Vandermonde tests", 202)
