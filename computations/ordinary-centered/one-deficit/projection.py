"""Second check by the binary invariant projector, then by bracket evaluation."""
from functools import cache
from itertools import permutations
from math import comb, factorial, lcm


@cache
def diagonal_polynomial(d, h):
    return tuple(comb(h, k)*comb(d+k, k) for k in range(h+1))


def diagonal(cols, b):
    # Coefficient of the original monomial in F^k E^k/(k!)^2, all k.
    a = [1]
    for d, h in cols:
        out = [0]*(len(a)+h)
        for k, u in enumerate(diagonal_polynomial(d, h)):
            for j, v in enumerate(a):
                out[j+k] += u*v
        a = out
    L = lcm(*range(1, b+2))
    return sum((-1)**k * v * (L//(k+1)) for k, v in enumerate(a))


def unordered(b, lo, cap):
    # Generate all partitions of each right-hand weight in one pass.
    if not b:
        yield ()
    for h in range(lo, min(b, cap)+1):
        for rest in unordered(b-h, h, cap):
            yield (h,)+rest


def profiles(b):
    for m in range(b//2+1):
        s = b-2*m
        for t in range(b+1):
            for pos in unordered(t, 1, b-2):
                if len(pos)>m:
                    continue
                for rest in unordered(b-t, 1, b-1):
                    if len(rest)<=s:
                        yield tuple((2, h) for h in (0,)*(m-len(pos))+pos) + \
                              tuple((1, h) for h in (0,)*(s-len(rest))+rest)


# At one coordinate of the proposed vector evaluation the three possible
# column values are (0,1), (1,1), (1,0). Expand the permanent by one row.
det = ((0, -1, -1), (1, 0, -1), (1, 1, 0))


@cache
def permanent(d, h):
    if not any(d):
        assert not any(h)
        return 1
    i = next(i for i, t in enumerate(d) if t)
    tail = d[:i]+(d[i]-1,)+d[i+1:]
    return sum(u*det[i][j]*permanent(tail, h[:j]+(u-1,)+h[j+1:])
               for j, u in enumerate(h) if u and i != j)


def vector(s, d, h):
    b = s+sum(d)
    assert sum(h) == s+1
    return tuple(permanent((s, x, b-s-x), (b-1-s, y, s+1-y))
                 for x, y in zip(d, h))


def separate(b):
    blocks = 0
    for m in range(1, b//2+1):
        # Pick one double as j. All others are equivalent by permutation.
        d = (2,)*(m-1)+(1,)*(b-2*m)
        n = len(d)
        for k, l in permutations(range(n), 2):
            ek = tuple(int(i == k) for i in range(n))
            el = tuple(int(i == l) for i in range(n))
            w = tuple(2*x+y for x, y in zip(ek, el))
            old = vector(2, d, w)
            new = []
            for e, c in ((ek, 2), (el, 1)):
                d1 = tuple(x+y-z for x, y, z in zip(d, w, e))
                new.append(tuple(c*v for v in vector(0, d1, e)))
            # Matching coefficients give a multiple of the original vector.
            # A single new term and the original are independent.
            r = next(i for i, v in enumerate(old) if v)
            total = tuple(x+y for x, y in zip(*new))
            assert all(x*old[r] == y*total[r] for x, y in zip(total, old))
            assert any(x*old[r] != y*new[0][r] for x, y in zip(new[0], old))
            blocks += 1
    return blocks


def main():
    if not __debug__:
        raise SystemExit('Turn on Python assertions')
    for b in (8, 10, 12, 14, 16):
        zeros = []
        count = 0
        for cols in profiles(b):
            value = diagonal(cols, b)
            assert value >= 0
            if not value:
                zeros.append(cols)
            count += 1
        assert zeros == ([((2, 1), (2, 1), (2, 1), (2, 5))] if b == 8 else [])
        print("b", b, "diagonals", count, "zero", len(zeros))
    for b in (10, 12, 14, 16, 18, 20, 30):
        print("b", b, "first-order blocks", separate(b))


if __name__ == "__main__":
    main()
