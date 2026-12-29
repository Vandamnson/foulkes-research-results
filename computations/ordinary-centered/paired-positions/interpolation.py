"""Integral checks of frame interpolation, including overlapping selected labels."""
from itertools import combinations, combinations_with_replacement, product
from random import Random
from math import prod

rng = Random(29122026)


def det(columns):
    # Fraction-free Gaussian elimination with row exchanges
    a = list(map(list, columns))
    n = len(a)
    sign = prev = 1
    for i in range(n-1):
        if a[i][i] == 0:
            t = next((j for j in range(i+1, n) if a[j][i]), None)
            if t is None:
                return 0
            a[t], a[i] = a[i], a[t]
            sign *= -1
        for j in range(i+1, n):
            for k in range(i+1, n):
                t = a[j][k]*a[i][i] - a[j][i]*a[i][k]
                assert t % prev == 0
                a[j][k] = t // prev
        prev = a[i][i]
    return sign*a[-1][-1]


def vector(r):
    return tuple(rng.randrange(-5, 6) for _ in range(r))


def frame_data(frame):
    r = len(frame) - 1
    indices = range(r+1)
    b = [det(frame[:i]+frame[i+1:]) for i in indices]
    phi = prod(b)
    data = []
    for i, j in combinations(indices, 2):
        rest = [k for k in indices if k not in (i, j)]
        cols = [frame[k] for k in rest]
        multiplier = (-1)**(i+j-1) * prod(b[k] for k in rest)
        for t, u in combinations(indices, 2):
            entry = det([frame[t]]+cols)*det([frame[u]]+cols)
            assert multiplier*entry == (phi if (i, j) == (t, u) else 0)
        data.append((frame[i], frame[j], cols, multiplier))
    return phi, data


def check_basis():
    for r in range(2, 8):
        counts = [0, 0]
        for n in range(15):
            frame = [vector(r) for i in range(r+1)]
            if n == 0:
                frame[-1] = frame[0]
            c = vector(r)
            phi, data = frame_data(frame)
            weights = [(v, w, m*det([c]+cols)**2) for v, w, cols, m in data]
            for i, j in combinations_with_replacement(range(r), 2):
                assert 2*phi*c[i]*c[j] == sum(m*(v[i]*w[j]+w[i]*v[j]) for v, w, m in weights)
            counts[bool(phi)] += 1
        assert min(counts) > 0
        print('rank', r, 'singular and nonsingular frames', *counts)


def check_overlap():
    # [c d a][c d b] T(f)T(g). Both selected labels are in both factors.
    tested = 0
    nonzero = 0
    for _ in range(35):
        c, d, a, b = (vector(3) for _ in range(4))
        s, f = frame_data([vector(3) for _ in range(4)])
        t, g = frame_data([vector(3) for _ in range(4)])
        left = 4*s*t*det([c, d, a])*det([c, d, b])
        right = 0
        for (v, w, I, z), (x, y, J, u) in product(f, g):
            multiplier = z*u*det([c]+I)**2 * det([d]+J)**2
            for p, q in ((v, w), (w, v)):
                for r, l in ((x, y), (y, x)):
                    right += multiplier*det([p, r, a])*det([q, l, b])
        assert left == right
        tested += 1
        nonzero += bool(left)
    assert nonzero
    print('overlap tests, nonzero examples', tested, nonzero)


if __name__ == '__main__':
    check_basis()
    check_overlap()
