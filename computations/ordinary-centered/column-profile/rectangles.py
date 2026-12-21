"""Integer multiplicities with three equal long columns and an odd center.

Use the transposed deficit product with three variables. Binary series are
evaluated at a power of two. The signed coefficient bound is checked using
a separate count of all terms, including the Weyl factors.
"""
from itertools import combinations, product, permutations
from collections import Counter
from math import comb, factorial, prod
from functools import cache
from transposed import sign, series, read

assert __debug__


def powers(n, f, h, steps):
    deficit = n-2-h
    assert 0 <= deficit and f >= 3
    cap = deficit+2
    # The site dimension is at most 8(f+1). Count all choices with
    # repetition, both binary inverses, both Weyl factors, and all signs.
    bound = comb(8*(f+1)+n, n)*comb(cap+2, 2)**3*factorial(3)*2
    bits = bound.bit_length()+1
    base = 1 << bits

    @cache
    def gaussian(u, v):
        if u < 0 or v < 0:
            return 0
        if u*v == 0:
            return 1
        return gaussian(u-1, v)+(gaussian(u, v-1) << (u*bits))

    @cache
    def factor(m, count, exterior):
        if exterior:
            return gaussian(m+1-count, count) << (bits*comb(count, 2))
        return gaussian(m, count)

    @cache
    def singles(triple):
        return prod(factor(f-2, j, False) for j in triple)

    @cache
    def doubles(triple, xyz):
        return prod(factor(f-1, j, True) for j in triple)*factor(f, xyz, False)

    # Counts of the three singleton types are determined after the other four.
    # Each coordinate is positive in exactly the types indexed by that letter.
    combined = {t: 0 for t in product(range(cap+1), repeat=3) if t[0] >= t[1] >= t[2]}
    for xyz, xy, xz, yz in product(range(cap+1), repeat=4):
        x0, y0, z0 = xyz+xy+xz, xyz+xy+yz, xyz+xz+yz
        if max(x0, y0, z0) > cap:
            continue
        front = doubles(tuple(sorted((xy, xz, yz))), xyz)
        for x in range(x0, cap+1):
            for y in range(y0, x+1):
                for z in range(z0, y+1):
                    u, v, w = x-x0, y-y0, z-z0
                    e = n-u-v-w-xy-xz-yz-xyz
                    if not 0 <= e <= f-2:
                        continue
                    combined[x, y, z] += (front*singles(tuple(sorted((u, v, w))))
                                          *factor(f-3, e, True))

    @cache
    def inverse(j):
        return (-1)**j*((base**(j+1)-1)//(base-1))

    total = 0
    for p in permutations(range(3)):
        a = tuple(deficit+t-i for i, t in enumerate(p))
        for t in product(*(range(i+1) for i in a)):
            total += (sign(p)*combined[tuple(sorted(t, reverse=True))]
                      *prod(inverse(u-v) for u, v in zip(a, t)))
    total *= 1-base
    ans = []
    for B in steps:
        # Previous signed digits can cause a borrow. Round to nearest first.
        shift = (B-3)*bits
        value = ((total+(1 << (shift-1) if shift else 0)) >> shift) % base
        assert 0 <= value <= bound
        ans.append(value)
    return ans


if __name__ == "__main__":
    tests = 0
    for n, f in ((5, 4), (5, 5), (6, 4), (6, 6), (7, 5)):
        tab = series(n, f, 3, 0, (n, n-1, n-2))
        for h in range(1, n-1):
            b = range(3, (n*f-3*h)//2+1)
            assert powers(n, f, h, b) == [read(tab, B-3, (), (n-h-2,)*3) for B in b]
            tests += len(b)
    print("Exact overlap with unspecialized series", tests, flush=True)
    print("a  h  B  S  T  S/T", flush=True)
    for a in (8, 12, 16, 20, 24, 28, 32):
        h, b = 3*a//4, a+1
        steps = [a*a//4, (a*b-3*h)//2]
        B0 = 3*a//4+comb(a//4+4, 2)
        start = 3
        interval = range(start, steps[1]+1)
        s = powers(a, b, h, interval)
        t = powers(b, a, h, interval)
        if h == a-2:
            # Full odd rectangle at gap one. Use the exterior power exception.
            values = Counter(comb(a-2,2)+sum(c) for c in combinations(range(a-1), 3))
            assert not any(s)
            assert all(T == values[B-3]-values[B-4] for B, T in zip(interval,t))
            print("exceptional full rectangle gaps from B0",
                  [B for B,T in zip(interval,t) if B >= B0 and T == 0])
        else:
            assert all((T > S) == (B >= B0) and S <= T for B, S, T in zip(interval,s,t))
        assert t[B0-start]-s[B0-start] == 1
        print("first positive difference at B =", B0, "tested through B =", steps[1], flush=True)
        for B in steps:
            S, T = s[B-start], t[B-start]
            assert T >= S >= 0
            print(a, h, B, S, T, "%.9f"%(S/T) if T else "undefined", flush=True)
