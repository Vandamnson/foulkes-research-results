"""Project X on tied and separated labels, then compare all paired groups."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import comb, prod
from pathlib import Path
from sys import path
path.insert(0, str(Path(__file__).resolve().parents[1]/"paired-alphabets"))
from paired import super_value
from strips import parts, principal
assert __debug__


@cache
def schur(p, letters):
    if not p:
        return 1
    n = len(p)
    vals = [1]+[0]*(p[0]+n-1)
    for x in letters:
        for i in range(1, len(vals)):
            vals[i] += x*vals[i-1]
    ans = 0
    for perm in permutations(range(n)):
        s = (-1)**sum(v > w for i, v in enumerate(perm) for w in perm[i+1:])
        ans += s*prod(vals[p[i]-i+j] if p[i]-i+j >= 0 else 0 for i, j in enumerate(perm))
    return ans


def times(left, right, cap):
    out = defaultdict(int)
    for (x, i, j, k, u), a in left.items():
        for (w, r, s, l, v), b in right.items():
            if i+j+r+s <= cap:
                out[tuple(m+n for m, n in zip(x, w)), i+r, j+s, k+l, u+v] += a*b
    return out


def groups(y, z, cap):
    for i, j in product(range(len(y)+1), range(len(z)+1)):
        if 0 < i+j <= cap:
            yield i, j, tuple(prod(a+b) for a in combinations(y, i) for b in combinations(z, j))


def calc(g, y, z, q, cap, paired):
    zero = () if paired else (0,)*g
    out = {(zero, 0, 0, 0, 0): 1}
    for i, j, letters in groups(y, z, cap):
        if paired:
            block = {}
            for k in range(cap//(i+j)+1):
                value = sum(schur(p, letters)*super_value(p, q)
                            for p in parts(k) if len(p) <= len(letters))
                block[zero, i*k, j*k, k, 0] = value
            for _ in range(2**(g-1)):
                out = times(out, block, cap)
        else:
            for x in product(range(2), repeat=g):
                odd = (len(y)+sum(x)+i+j)%2
                for a in letters:
                    block = {}
                    for k in range(cap//(i+j)+1):
                        value = a**k*principal((1,)*k if odd else (k,), q)
                        block[tuple(k*t for t in x), i*k, j*k, k, 0] = value
                    out = times(out, block, cap)
    # Absolute external factors. Keep site count and signed degree separate.
    for i, j, letters in groups(y, z, cap):
        if i+j == 1:
            for a in letters:
                for t in [1, q**(i-j)]:
                    out = times(out, {(zero, i*k, j*k, 0, k): (a*t)**k
                                      for k in range(cap+1)}, cap)
                if paired:
                    out = times(out, {(zero, i*k, j*k, 0, k): comb(g, k)*a**k
                                      for k in range(g+1)}, cap)
                else:
                    for r in range(g):
                        vec = tuple((i-j)*int(r == k) for k in range(g))
                        out = times(out, {(zero, 0, 0, 0, 0): 1, (vec, i, j, 0, 1): a}, cap)
        if (i, j) == (1, 1):
            for a in letters:
                out = times(out, {(zero, 0, 0, 0, 0): 1, (zero, 1, 1, 0, 1): a}, cap)
    return out


@cache
def dim(shape):
    return prod(Q(v-w+j-i, j-i) for i, v in enumerate(shape)
                for j, w in enumerate(shape) if i < j)


def labels(table, alpha):
    data = defaultdict(int)
    for (x, i, j, k, u), val in table.items():
        b = tuple(a-w-r for r, (a, w) in enumerate(zip(alpha, x)))
        if len(b) == len(set(b)):
            label = tuple(w+r for r, w in enumerate(sorted(b, reverse=True)))
            assert min(label, default=0) >= 0
            sign = (-1)**sum(v < w for r, v in enumerate(b) for w in b[r+1:])
            data[label, i, j, k, u] += sign*val
    assert min(data.values()) >= 0
    out = defaultdict(int)
    for (label, i, j, k, u), val in data.items():
        if val:
            out[i, j, k, u] += val*dim(label)/dim(alpha)
    return out, sum(v > 0 for v in data.values())


if __name__ == "__main__":
    for g, l, h, cap in [(1, 3, 3, 5), (2, 2, 3, 5), (3, 3, 2, 4), (3, 4, 3, 4)]:
        y, z = tuple(range(1, l+1)), tuple(range(3, 3+h))
        q = Q(5, 7)
        full = calc(g, y, z, q, cap, False)
        expected, _ = labels(calc(g, y, z, q, cap, True), ())
        stats = []
        for alpha in [(cap,)*g, tuple(cap+g-i for i in range(g))]:
            seen, k = labels(full, alpha)
            assert expected == seen
            stats.append(k)
        print("ranks", g, l, h, "cap", cap, "coefficients", len(expected), "labels", *stats, flush=True)
