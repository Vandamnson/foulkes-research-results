"""Cycle extraction vs bracket products, including the odd complement."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from pathlib import Path
from sys import path

path.insert(0, str(Path(__file__).resolve().parents[1] / "mixed-center"))
from mixed import direct, perms, mixed

assert __debug__


def shapes(size, length, cap):
    if length == 0:
        if size == 0:
            yield ()
        return
    for part in range(min(size, cap), (size - 1) // length, -1):
        for tail in shapes(size - part, length - 1, part):
            yield (part,) + tail


@cache
def products(n, degree, letters, exterior, cap):
    table = [Counter() for _ in range(n + 1)]
    table[0][(0,) * letters] = 1
    for word in combinations_with_replacement(range(letters), degree):
        alpha = tuple(word.count(i) for i in range(letters))
        # Backwards for distinct generators, forwards for arbitrary powers.
        counts = range(n, 0, -1) if exterior else range(1, n + 1)
        for k in counts:
            for w, dim in table[k - 1].items():
                v = tuple(x + y for x, y in zip(w, alpha))
                if max(v) <= cap:
                    table[k][v] += dim
    return table[n]


def complement(part, n, degree, c):
    rho = tuple(c - i for i in reversed(part + (0,) * (n - len(part))))
    # Every shifted coordinate on the torus is at most c+n-1.
    tab = products(n, c - degree, n, c % 2, c + n - 1)
    value = sum(sign * tab[tuple(x + y for x, y in zip(rho, shift))]
                for shift, sign in perms(n))
    return rho, value


def small_table():
    for a in (1, 2, 3):
        assert direct(4, a, (4,)*a) == 1
        row = []
        for b in range(4, 8):
            positive = []
            for lam in shapes(a*b, a, b+2):
                rho, source = complement(lam, a, b, b+2)
                assert source == direct(a, b, lam) <= 1
                if source:
                    value = direct(b, a, lam)
                    assert value
                    positive.append(value)
            row.append((len(positive), min(positive)))
        print("Section 15, a =", a, row)
    products.cache_clear()


def test():
    total = Counter()
    for a, b in [(2, 3), (2, 4), (3, 4), (3, 5), (4, 5), (5, 6)]:
        c = b + 2
        for part in shapes(a * b, a, c):
            lam = tuple(i for i in part if i)
            s, t = direct(a, b, lam), direct(b, a, lam)
            rho, sc = complement(part, a, b, c)
            assert s == sc
            total["source complements"] += 1
            if b <= 5:
                _, tc = complement(part, b, a, c)
                assert tc == t
                total["target complements"] += 1
            if b % 2 == 0:
                assert s == int(all(i % 2 == 0 for i in rho))
                total["symmetric quadratic cases"] += 1
            elif s:
                assert rho[1:].count(0) <= a + 1 - rho[0]
                assert sum(i > 1 for i in rho[1:]) <= 2*a - 2*rho[0] + 2
                total["positive exterior cases"] += 1
                p = b - a + 1
                if part[-1] < b+1:
                    core = (b+1,)*(p-1) + (b+1-part[-1],)
                    omega = tuple(i-1 for i in rho[1:] if i>1)
                    zeros = rho[1:].count(0)
                    assert sum(omega) == part[-1]-p+zeros
                    assert t == mixed(b, p, 1, core+omega, (1,)*zeros)
                    total["mixed odd targets"] += 1
            total["positive sources"] += bool(s)
            assert s <= t
        products.cache_clear()
    for key, count in sorted(total.items()):
        print(key, count)
    # Small rectangles can fail before the threshold of (20).
    for p, top in ((2, 4), (3, 3), (4, 2)):
        for height in range(1, top + 1):
            n = 2 * height
            lam = (n,) * p + (2,) * height
            value = direct(n, p + 1, lam)
            print("p", p, "t", height, "paired target", value)
            assert value >= 0 and (p + height <= n or value == 0)


if __name__ == "__main__":
    test()
    small_table()
