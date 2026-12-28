"""Recover the occupied classes by ordinary Weyl extraction and test the area limit."""
from collections import Counter
from correction import add, mul, clean, positive, corrected, independent_rows, G
from character import K, partial, coeff, wedge


def main():
    counts = Counter()
    for r in range(3, 8):
        nu = (3,)*(r-1)
        p = sum(nu)
        for c in range(r+1, 13):
            occupied = {}
            for n in range(r+1, p+4):
                f = K(n, c, nu)
                g = corrected(r, n, c)
                assert positive(g)
                v = clean(add(f, g, -1))
                for j, W in occupied.items():
                    v = clean(add(v, mul(W, G(c, n-j)), -1))
                assert positive(v)
                if n > p:
                    assert not v
                    counts["zero above area"] += 1
                elif v:
                    occupied[n] = v
                if n == 2*r:
                    raw = independent_rows(r, n, c)
                    assert sum(raw) > sum(g)
                    counts["changed at the boundary"] += 1
                counts["full characters"] += 1
            for n in range(p+1, p+4):
                # Consecutive ordinary numerators above the area are determined
                # by the correction alone, without any reconstruction below it.
                if n-1 < 2*r:
                    continue
                left = right = ()
                for j in range(n-r):
                    left = add(left, mul(wedge(c, j), K(n-j, c, nu)), (-1)**j)
                    right = add(right, mul(wedge(c, j), corrected(r, n-j, c)), (-1)**j)
                assert clean(left) == clean(right)
                counts["outer numerators without occupied terms"] += 1
            partial.cache_clear()
            coeff.cache_clear()
        print("r", r, "through 12 in the inner degree")
    for k, v in sorted(counts.items()):
        print(k, v)


if __name__ == "__main__":
    main()
