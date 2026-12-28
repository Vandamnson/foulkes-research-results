"""The lower bound and full ordinary characters, using transverse Weyl extraction."""
from collections import Counter
from functools import cache
from base import K, partial, coeff, G, clean, mul, add, string
from kernels import common, positive
from character import occupied, wedge, pieces, rows
from switches import cancellation


@cache
def small(n, c, s):
    assert s <= n < 2*s-2
    nu = (3,)*(s-2)
    v = ()
    for i in range(n-s+1):
        v = add(v, mul(wedge(c, i), K(n-i, c, nu)), (-1)**i)
    return clean(v)


def compare(s, e, a, b, counts):
    nu = (3,)*(s-3)+(3-e,)
    assert a > s and e in (0, 1, 2)
    if not e:
        assert a < 2*s-2
    if e:
        assert rows(nu, b) == (((s-2, -s-3, s, 1),) if e == 1
                                else ((s-1, 4-s, s-2, 1),))

    def P(n, c):
        if not e and n > a:
            assert n == s+2
            return G(n, c-s)  # Only the reserved scalar copy is used here.
        return occupied(n, c, nu) if e else small(n, c, s)

    def reserved(n, c):
        if n == s:
            return P(n, c)
        if e == 1 and n == s+1:
            return mul(string(s), G(n, c-s))
        if not e and n == s+1:
            return P(n, c)
        if not e and n == s+2:
            return G(n, c-s)
        return ()

    def remaining(n, c):
        return clean(add(P(n, c), reserved(n, c), -1))

    def compare_at(n, f):
        src = mul(f(n, b), G(b, a-n)) if n <= a else ()
        dst = mul(f(n, a), G(a, b-n))
        return clean(add(dst, src, -1))

    J = common((a+b-2*s)//2, 0) if (b-a) % 2 else (1,)
    good = ((b-a) % 2 == 0 or a == s+1)
    free = ()
    lower = ()
    limit = max(a, s+2) if e == 0 else min(b, sum(nu))
    source = ()
    for n in range(s, limit+1):
        if n <= a:
            source = add(source, mul(P(n, b), G(b, a-n)))
        assert positive(remaining(n, a)) and positive(remaining(n, b))
        free = add(free, compare_at(n, reserved))
        g = compare_at(n, remaining)
        if good or n >= a:
            assert positive(g)
        assert positive(mul(J, g))
        lower = add(lower, g)
        counts["site indices"] += 1

    if e < 2:
        assert clean(free) == cancellation(s, a, b, e)
    else:
        assert not clean(free)
    assert positive(mul(J, free))
    if good:
        assert positive(free)
    lower = clean(add(lower, free))
    delta = clean(add(K(b, a, nu), K(a, b, nu), -1))
    difference = clean(add(delta, lower, -1))
    if not e:
        assert clean(source) == K(a, b, nu)
        assert positive(difference)
    else:
        z = clean(add(dict(pieces(b, a, nu))[0], dict(pieces(a, b, nu))[0], -1))
        assert z == difference
        if s % 2 and (b-a) % 2 == 0:
            assert positive(difference)
        if a < 2*s-1-e:
            assert clean(source) == K(a, b, nu) and positive(difference)
    if good and (not e or a < 2*s-1-e or s % 2 and (b-a) % 2 == 0):
        assert positive(delta)
        counts["covered ordinary inputs"] += 1
        counts["covered top-row choices"] += (a*b-sum(nu))//2-2
    counts["inputs by final part", 3-e] += 1
    counts["tested negative unrepaired base terms"] += int(not positive(compare_at(s, P)))


def main():
    counts = Counter()
    for s in range(4, 9):
        for e in (0, 1, 2):
            for a in range(s+1, 11):
                if not e and a >= 2*s-2:
                    continue
                for b in range(a+1, a+5):
                    compare(s, e, a, b, counts)
            partial.cache_clear()
            coeff.cache_clear()
            print("s", s, "last part", 3-e, "done")
    for k, v in sorted(counts.items(), key=lambda u: str(u[0])):
        print(k, v)


if __name__ == "__main__":
    main()
