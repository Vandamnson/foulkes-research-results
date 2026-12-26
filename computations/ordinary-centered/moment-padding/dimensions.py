"""Fixed-frame interpolation, copies, reserved exterior lists and exponents."""
from math import comb
from itertools import product


def dims(t, m):
    return tuple(comb(t+m+j-1, t-1) for j in (-2, -1, 0, 1))


def cyclic(f, s):
    short = (f//2)*comb(f//2+s//2-1, f//2-1)
    n = comb(f+s-1, s)
    assert 3*short <= n and 3*(f*f+f) <= n
    assert n-short-f*f-f >= comb(f+s-3, s-1)
    strings = sum(comb(s-j+f-3, f-3)*((j+1)//2) for j in range(s+1))
    assert strings > f*f-f
    # Disjoint supports in the two families of first derivatives of the frame.
    occupied = {}
    for i in range(f):
        v = {(i, s-1)}
        occupied[frozenset(v)] = i
        for a, b, u, w in [(i, (i+1)%f, s-3, 2), ((i-1)%f, i, s-2, 1)]:
            term = frozenset(((a, u), (b, w)))
            assert term not in occupied
            occupied[term] = i+f
    assert len(occupied) == 3*f


def run(t, m, f):
    g = f-t
    d = m+g
    G, P, A, Q = dims(f, d)
    c, p, a, q = dims(t, m)
    assert all(x >= 3*y for x, y in zip((G, P, A, Q), (c, p, a, q)))
    assert G-c >= 5*f and A-a >= 3*f+g
    for p0, p2 in product([0, a], [0, c]):
        pair, empty = 5*f+p2, 3*f+g+p0
        assert 2*f <= pair <= G and 3*f <= empty <= A
        assert pair-2*f-empty == p2-g-p0
    for k, h in product({2, 3, p}, {0, 1, q}):
        assert P-p >= k and Q-q >= h
        assert comb(k, 2)*(G-c) >= k*f+1
        assert k*(G-c) >= f and k*(A-a) >= f
        assert comb(k, 2)*(P-p) >= k+1 and k*(P-p) >= 1
        source = 3+comb(t, 2)+k*(p-1)+h*(q-1)
        target = k*(P-k)-(f*f-1)+h*(Q-h)
        assert target > source
        yield target-source, t, m, f, k, h


if __name__ == "__main__":
    tested, frames = 0, 0
    best = (10**12,)
    for f in range(6, 62):
        for s in range(4, f-1):
            cyclic(f, s)
            frames += 1
        for t in range(5, f):
            for m in range(4, t):
                for result in run(t, m, f):
                    best = min(best, result)
                    tested += 1
    print("dimensions and degrees", frames)
    print("pivot and exponent comparisons", tested)
    print("minimum gain t m f k h", *best)
