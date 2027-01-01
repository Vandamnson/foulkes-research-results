"""Exact Fischer norms for projected matrix derivatives and site balancing."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import comb, factorial, prod
from random import Random


def norm_inner(f, g):
    return sum(c * g.get(ex, 0) * prod(map(factorial, ex))
               for ex, c in f.items())


def root(f, terms):
    # Each tuple gives sign, creation index (or None), annihilation index.
    out = defaultdict(int)
    for ex, c in f.items():
        for sign, i, j in terms:
            if not ex[j]:
                continue
            row = list(ex)
            row[j] -= 1
            if i is not None:
                row[i] += 1
            out[tuple(row)] += c * sign * ex[j]
    return {ex: c for ex, c in out.items() if c}


@cache
def basis(r, s):
    # Row-major storage of a 2 by 2 matrix. Start on the joint highest line.
    top = {(r-i, i, i, s-i): (-1)**i * comb(s, i) for i in range(s+1)}
    out = {}
    for u in range(r-s+1):
        f = top
        for v in range(r-s+1):
            assert f
            out[u, v] = f, norm_inner(f, f)
            f = root(f, [(1, 1, 0), (1, 3, 2)])
        assert not f
        top = root(top, [(1, 2, 0), (1, 3, 1)])
    assert not top
    return out


def specht(r, s):
    return comb(r+s, s) - (comb(r+s, s-1) if s else 0)


def projection_checks(limit):
    edges = columns = 0
    for m in range(1, limit+1):
        order = 0
        for s in range(m//2+1):
            r = m-s
            order += len(basis(r, s))
            for p, q in [(r-1, s), (r, s-1)]:
                if p < q or q < 0:
                    continue
                edges += 1
                rows = basis(p, q)
                for (u, v), (f, norm) in basis(r, s).items():
                    projection = Fraction(0)
                    for i in range(4):
                        df = root(f, [(1, None, i)])
                        # There is at most one predecessor line of these weights.
                        key = (s + u - i//2 - q, s + v - i%2 - q)
                        if key in rows:
                            h, hn = rows[key]
                            projection += Fraction(norm_inner(h, df)**2, hn)
                    assert projection > 0
                    assert projection*specht(r, s) == m*norm*specht(p, q)
                    columns += 1
        assert order == comb(m+3, 3)
    print("matrix degree up to", limit, "removable edges", edges, "columns", columns)


def balance_checks():
    rng = Random(20270101)
    # Variables x_1,x_2,y_1,y_2, with y contragredient.
    trials = 0
    for _ in range(200):
        f = {}
        for a in range(6):
            for b in range(6):
                for c in range(6):
                    d = b-a+c+2
                    if d >= 0:
                        f[a, b, c, d] = rng.randint(-9, 9)
        down = root(f, [(1, 1, 0), (-1, 2, 3)])
        up = root(f, [(1, 0, 1), (-1, 3, 2)])
        assert norm_inner(down, down) - norm_inner(up, up) == 2*norm_inner(f, f)
        assert all(a-c == b-d for a, b, c, d in down)
        trials += 1
    print("exact mixed-site commutator and balanced support", trials)


if __name__ == "__main__":
    projection_checks(12)
    balance_checks()
