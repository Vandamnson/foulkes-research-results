"""Small exact character checks for Stable.md. Python standard library."""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations, product

RANK, PMAX, KMAX = 3, 7, 19
LIMIT = KMAX + 3 * PMAX + 3
weights = [tuple(v) for v in product(range(PMAX + 1), repeat=RANK)
           if 1 <= sum(v) <= PMAX]
weights.sort(key=sum)
shapes = [v for v in weights if v[0] >= 2 and list(v) == sorted(v, reverse=True)]


def coords(x, y, sign=1):
    return tuple(a + sign * b for a, b in zip(x, y))


def occupancy(cap=None, kind="raw"):
    # Count by transverse weight, number of mixed sites, actual y-degree.
    rows = [defaultdict(int) for _ in range(PMAX + 1)]
    rows[0][((0,) * RANK, 0, 0)] = 1
    for beta in weights:
        d = sum(beta)
        minimum = 0 if kind == "raw" else 2 if d == 1 else int(kind == "I")
        maximum = LIMIT if cap is None else cap - d
        for i in range(minimum, maximum + 1):
            for p in range(d, PMAX + 1):
                for (gamma, r, u), count in rows[p - d].items():
                    if u + i <= LIMIT:
                        w = coords(gamma, beta)
                        rows[p][w, r + 1, u + i] += count
    return rows


@lru_cache(None)
def rectangle(height=None, width=None):
    h = LIMIT if height is None else min(height, LIMIT)
    w = LIMIT if width is None else min(width, LIMIT)
    table = [1] + [0] * LIMIT
    for j in range(1, h + 1):
        for k in range(LIMIT, w + j - 1, -1):
            table[k] -= table[k - w - j]
        for k in range(j, LIMIT + 1):
            table[k] += table[k - j]
    assert min(table) >= 0
    return tuple(v - (table[i - 1] if i else 0) for i, v in enumerate(table))


def characters(rows, n=None, cap=None, marked=False, pure=True):
    # Pure scalar strings already differenced by 1-z.
    chars = defaultdict(int)
    for row in rows:
        for (beta, r, u), count in row.items():
            if n is not None and n < r:
                continue
            k = u if marked else u - r
            if not pure:
                chars[beta, k] += count
                continue
            rect = rectangle(None if n is None else n - r,
                             None if cap is None else cap - 1)
            for offset in range(min(LIMIT - k, LIMIT) + 1):
                if rect[offset]:
                    chars[beta, k + offset] += count * rect[offset]
    return chars


alternants = []
for perm in permutations(range(RANK)):
    sign = (-1) ** sum(perm[i] > perm[j] for i in range(RANK)
                       for j in range(i + 1, RANK))
    alternants.append((tuple(perm[i] - i for i in range(RANK)), sign))
bits = list(product((0, 1), repeat=RANK))
zero = (0,) * RANK


@lru_cache(None)
def instructions(shape, mode):
    result = defaultdict(int)
    for shift, sign in alternants:
        for x in bits if mode else [zero]:
            for y in bits if mode == 2 else [zero]:
                v = coords(coords(coords(shape, shift), x, -1), y, -1)
                if min(v) >= 0:
                    result[v, sum(y)] += sign * (-1) ** (sum(x) + sum(y))
    return [(v, offset, c) for (v, offset), c in result.items() if c]


def coeff(table, nu, k, mode=0):
    # Mode 1 takes transverse translation, mode 2 also takes y-highest.
    return sum(sign * table.get((v, k + offset), 0)
               for v, offset, sign in instructions(nu, mode))


def rectangle_loss(b0):
    f = [1] + [0] * LIMIT
    for i in range(b0, LIMIT + 1):
        for _ in range(2):
            for j in range(LIMIT, i - 1, -1):
                f[j] += f[j-i]
    f[0] = 0
    return f


def main():
    assert __debug__
    assert len(shapes) >= 20
    raw, J, I = [occupancy(kind=kind) for kind in ("raw", "J", "I")]
    scalar, stable, upper = [characters(r) for r in (raw, J, I)]
    upper_direct = characters(raw, marked=True)
    raw_nopure, j_nopure, i_nopure = [characters(r, pure=False)
                                     for r in (raw, J, I)]
    stable_checks, finite_checks = 0, 0
    constants = {}
    for nu in shapes:
        p = sum(nu)

        def surplus(k):
            if k < -p:
                return 0
            assert k + p <= LIMIT
            return coeff(j_nopure, nu, k) - coeff(i_nopure, nu, k)

        for k in range(-p, KMAX + 1):
            value = coeff(stable, nu, k)
            baseline = coeff(upper, nu, k)
            assert value == coeff(scalar, nu, k, 2)
            assert baseline == coeff(upper_direct, nu, k, 1)
            assert value >= baseline >= 0 and surplus(k) >= 0
            cost = coeff(raw_nopure, nu, k)
            income = sum(surplus(h) for l in range(p + 1)
                         for h in range(-p, k + 2*l + 1))
            income += sum((t + 1) * surplus(k + 2*p - 3 - t)
                          for t in range(max(0, k + 3*p - 2)))
            assert 0 <= cost <= income
            constants[nu, k] = value, baseline, coeff(scalar, nu, k)
            stable_checks += 1

    for a in (5, 6, 7, 8, 9, 10, 12, 15):
        finite = occupancy(cap=a)
        finite_scalar = characters(finite, a + 1, a)
        good = characters(finite)
        finite_marked = characters(raw, a - 1, marked=True)
        for nu in shapes:
            p = sum(nu)
            if p > a - 2:
                continue
            b0 = a - 1 - p
            loss = rectangle_loss(b0)
            for k in range(KMAX + 1):
                if 2 * (a + 1 + k) + p > a*a:
                    continue

                j, i, m = constants[nu, k]
                j0 = coeff(finite_scalar, nu, k, 2)
                i0 = coeff(finite_marked, nu, k, 1)
                m0 = coeff(finite_scalar, nu, k)
                m1 = coeff(good, nu, k)
                assert 0 <= i0 <= i
                assert 0 <= j0 <= j and 0 <= j-j0 <= m-m0
                assert 0 <= m0 <= m1 <= m
                assert m1-m0 <= sum(loss[b] * constants[nu, k-b][2]
                                    for b in range(b0, k+p+1))
                assert m-m1 <= sum(constants[nu, k-b][2]
                                    for b in range(b0, k+p+1))
                finite_checks += 1
    print("rank", RANK, "shapes", len(shapes), "through size", PMAX)
    print("stable identities and profile bounds", stable_checks)
    print("finite kernel, inclusion and two loss bounds", finite_checks)


if __name__ == "__main__":
    main()
