"""Check simultaneous ordinary and transposed letters by two integer methods."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys

assert __debug__
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sum-bound"))
from characters import partitions, orbits, decompose


def transpose(shape):
    return tuple(sum(r > i for r in shape) for i in range(max(shape, default=0)))


def extractor(f, c, sizes):
    # Coordinates: x, T+, T-, X+, X-. The omitted binary letter is one.
    dim = sum(sizes) + 1
    offset = 1
    groups = []
    for k in sizes:
        groups.append(tuple(range(offset, offset+k)))
        offset += k
    tp, tm, xp, xm = groups
    rp, rm = (None, 0) + tp, tm
    ext = xp + xm

    @cache
    def site(n, w):
        if min(w) < 0:
            return 0
        if n == 0:
            return int(not any(w))
        if any(w[i] > n for i in ext):
            return 0
        if w[0] > n*(f-c)+sum(w[i] for i in tm+xm)-sum(w[i] for i in tp+xp):
            return 0
        total = 0
        for l in range(1, n+1):
            bounds = [range(1+min(w[i]//l, 1 if i in ext else w[i]))
                      for i in range(1, dim)]
            for alpha in product(*bounds):
                a = (0,) + alpha
                cap = f-c+sum(a[i] for i in tm+xm)-sum(a[i] for i in tp+xp)
                sign = (-1)**((l-1)*(c+sum(a[i] for i in ext)))
                rem = tuple(x-l*y for x, y in zip(w[1:], alpha))
                total += sign*sum(site(n-l, (w[0]-l*j,)+rem)
                                  for j in range(min(cap, w[0]//l)+1))
        v, r = divmod(total, n)
        assert v >= 0 and r == 0
        return v

    factors = []

    def add(i, j, power, inverse=False):
        factors.append((tuple((k == i)+power*(k == j) for k in range(dim)), inverse))

    # Reverse multiplication order. For a ratio remove exponents from
    # later letters first. Unused positive powers can then be discarded.
    for axis in (xp, xm):
        for j in range(len(axis)-1, 0, -1):
            for i in range(j):
                add(axis[j], axis[i], -1)
    for i, j in product(xp, xm):
        add(i, j, 1)
    for axis, same in ((xp, rp), (xm, rm)):
        for i in axis:
            for j in same:
                add(i, j, -1, True)
    for axis in (rp, rm):
        for j in range(len(axis)-1, 0, -1):
            for i in range(j):
                add(axis[j], axis[i], -1)
    for axis, other in ((xp, rm), (xm, rp)):
        for i, j in product(axis, other):
            add(i, j, 1, True)
    for i, j in product(rp, rm):
        add(i, j, 1)

    for i, (step, _) in enumerate(factors):
        for j, v in enumerate(step):
            if v > 0:
                assert all(later[j] >= 0 for later, _ in factors[i+1:])

    @cache
    def read(n, w, i=0):
        # All ratios crediting a coordinate precede any step debiting it.
        if min(w) < 0:
            return 0
        if i == len(factors):
            return site(n, w)
        step, inv = factors[i]
        cap = min(x for x, a in zip(w, step) if a == 1) if inv else 1
        return sum((-1)**k*read(n, tuple(x-k*a for x, a in zip(w, step)), i+1)
                   for k in range(cap+1))

    return read


def check():
    counts = Counter()
    for n, f in ((3, 4), (4, 3), (4, 5), (5, 4), (5, 5), (6, 3), (6, 4)):
        # The reference computation uses no determinant twist or parity rule.
        direct = decompose(list(partitions(n*f, n)), lambda w: orbits(w, f, f)[n])
        jobs = {}
        for weight, expected in direct.items():
            if len(weight) < 2:
                continue
            A, B, *tail = weight + (0,)*(n-len(weight))
            for c in range(min(3, B, f)+1):
                pos = tuple(v-c for v in tail if v > c)
                neg = tuple(c-v for v in reversed(tail) if v < c)
                for p, m in product(range(min(2, len(pos))+1), range(min(2, len(neg))+1)):
                    if p+m == 0:
                        continue
                    letters = pos[:p], neg[:m], transpose(pos[p:]), transpose(neg[m:])
                    sizes = tuple(map(len, letters))
                    if sum(sizes) > 4 or sum(map(sum, letters)) > 8:
                        continue
                    w = (B-c,)+sum(letters, ())
                    jobs.setdefault((c, sizes), []).append((w, expected, A == B))
        for (c, sizes), inputs in jobs.items():
            read = extractor(f, c, sizes)
            for w, expected, tie in inputs:
                got = read(n, w)
                assert got == expected, (n, f, c, sizes, w, expected, got)
                p, m, u, v = sizes
                counts["coefficients"] += 1
                counts["positive multiplicities"] += got > 0
                counts["binary ties"] += tie
                counts["ordinary and exterior"] += bool(u+v)
                counts["same-sign inverse crossings"] += bool(p*u+m*v)
                counts["opposite-sign inverse crossings"] += bool(p*v+m*u)
                counts["all four groups"] += all(sizes)
    for key, val in counts.items():
        assert val, key
        print(key, val)


if __name__ == "__main__":
    check()
