"""Integer checks for rectangular products, tied heights, residues and label counts."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod

assert __debug__


def det(m):
    if not m:
        return 1
    return sum((-1)**j * a * det([row[:j] + row[j+1:] for row in m[1:]])
               for j, a in enumerate(m[0]))


def ordered_sites():
    # Dual Vandermonde frames in the mixed zero set. All minors are nonzero.
    tests = minors = 0
    for i, j in product(range(1, 5), repeat=2):
        for m in range(i + j, i + j + 3):
            cols = range(1, m + 1)
            weights = [Fraction(1, prod(t - u for u in cols if u != t)) for t in cols]
            y = [[t ** r for t in cols] for r in range(i)]
            x = [[w * t ** r for w, t in zip(weights, cols)] for r in range(j)]
            assert all(sum(a*b for a, b in zip(yrow, xrow)) == 0 for yrow in y for xrow in x)
            for arr in (x, y):
                for subset in combinations(range(m), len(arr)):
                    assert det([[row[s] for s in subset] for row in arr]) != 0
                    minors += 1
            tests += 1
    print("orthogonal row pairs", tests, "nonzero minors", minors)


def conductor():
    # D=1, L=2, R=1. Columns give (first count, second count, negative count).
    # Low blocks (1,0,0), (0,2,1). High blocks from k=2 at 2 and 6 sites.
    blocks = [(1, 0, 0), (0, 2, 1), (6, 0, 4), (0, 10, 14)]
    checks = ties = 0
    for x, y in product(range(0, 3601, 360), repeat=2):
        lo, hi = y//2, 2*x//3 + 7*y//5
        for z in range(0, hi + 361, 360):
            found = False
            for s in range(y//10 + 1):
                h, mod = divmod(z - lo - 9*s, 4)
                if mod or h < 0 or 6*h > x:
                    continue
                counts = (x - 6*h, (y - 10*s)//2, h, s)
                assert min(counts) >= 0
                assert [sum(c*a for c, a in zip(counts, row)) for row in zip(*blocks)] == [x, y, z]
                found = True
                break
            assert found == (lo <= z <= hi)
            checks += 1
            ties += int(found and x == 0 and y > 0)
    print("two-height integer comparisons", checks, "feasible tied cases", ties)


def residue_tests():
    checks = 0
    for l, r in product(range(1, 6), repeat=2):
        for d in range(-5, 6):
            step = 12 * max(1, abs(d))
            mod = step if d else step*l*r
            for q in range(1, l + 1):
                for a in range(60, 70):
                    # Artificial column counts to test the exact charge, including tails.
                    p = [(i*a**3 + q*a) % 9013 for i in range(1, l+1)]
                    t = [(j*a**2 + q**3) % 7499 for j in range(1, r+1)]
                    def mass(x):
                        return sum(i*h for i, h in enumerate(x, 1))
                    tail = mass(p) - mass(t) - d*(a+q)
                    x = [h % mod for h in p]
                    y = [h % mod for h in t]
                    diff = tail - mass(x) + mass(y)
                    if d:
                        assert diff % d == 0
                    else:
                        assert diff % (step*l*r) == 0
                        x[-1] += max(0, diff)//l
                        y[-1] += max(0, -diff)//r
                        assert mass(x) - mass(y) == tail
                    assert all((h-k) % step == 0 for h, k in zip(p+t, x+y))
                    checks += 1
    print("charge and column divisibility checks", checks)


def compositions(k, n):
    if k < 0:
        return 0
    return int(k == 0) if n == 0 else comb(k+n-1, n-1)


def encoding():
    checks = no_core = 0
    for l, r, d in product(range(1, 6), range(1, 4), range(-3, 5)):
        f = l+r-1
        for q in range(1, l+1):
            for p, z in product(range(4), repeat=2):
                if not p+z:
                    continue
                source = target = i = 0
                for j in range(41):
                    source += compositions(j+d-q-p, l-q)*compositions(j-z, r)
                    while source > target:
                        i += 1
                        k = 10+p+z+i
                        target += compositions(k+d-p, l)*compositions(k-z, r)
                    # Sum lower bound from (14) by a hockey-stick identity.
                    assert target >= comb(i+f-1, f)
                    if l == q and j >= p-d+q:
                        assert source == compositions(p-d+q-z, r)
                        no_core += 1
                    assert source <= (j+10)**(f-q)
                    checks += 1
    print("cumulative label counts", checks, "including empty first core", no_core)


if __name__ == "__main__":
    ordered_sites()
    conductor()
    residue_tests()
    encoding()
