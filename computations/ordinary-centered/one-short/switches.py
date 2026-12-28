"""The free comparison identity and the two cancellations."""
from collections import Counter
import sys
sys.path.insert(0, "../spinor-transfer")
from kernels import G, mul, add, clean, string, positive, factor


def diff(a, b, n, h):
    return clean(add(mul(G(a, b-n), G(n, a-h)), mul(G(b, a-n), G(n, b-h)), -1))


def cost(a, b, n, u):
    return tuple(-v for v in diff(a, b, n, n+u))


def check(s, a, b, u, counts):
    f = ()
    for i in range(min(a-s, u)+1):
        n = s+i
        g = cost(a, b, n, u)
        assert positive(mul(g, factor(a+b-2*n)))
        counts["individual costs"] += 1
        f = add(f, mul(G(i, u-i), g))
    assert clean(f) == diff(a, b, s+u, s)
    counts["free identities"] += 1
    if s+u > a:
        counts["identities crossing the shorter side"] += 1


def cancellation(s, a, b, e):
    n = s+1
    if e == 1:
        x = add(mul(string(s), diff(a, b, s, s+1)),
                mul(string(2), diff(a, b, s, s+2)), -1)
        x = add(x, mul(string(s), diff(a, b, n, s)))
        y = add(mul(string(s), cost(a, b, n, 1)),
                mul(string(2), cost(a, b, s, 2)))
    else:
        # The middle term in the Hilbert numerator has equal characters.
        x = add(diff(a, b, s, s+2), diff(a, b, s+2, s))
        x = add(x, mul(G(3, s-4), diff(a, b, n, s)))
        x = add(x, mul(mul(string(2), string(s+2)), cost(a, b, n, 1)))
        x = add(x, mul(string(2), diff(a, b, n, n+2)))
        y = add(mul(G(3, s-4), diff(a, b, n, s)),
                mul(mul(string(2), string(s+2)), cost(a, b, n, 1)))
        y = add(y, cost(a, b, s+2, 2))
    assert clean(x) == clean(y), (s, a, b, e)
    if (b-a) % 2 == 0 or a == s+1:
        assert positive(y)
    return clean(y)


def main():
    counts = Counter()
    for s in range(1, 11):
        for a in range(s, s+9):
            for b in range(a+1, a+7):
                for u in range(1, 9):
                    check(s, a, b, u, counts)
                if s >= 4 and a > s:
                    for e in (0, 1):
                        cancellation(s, a, b, e)
                        counts["paired cancellations"] += 1
    for k, v in sorted(counts.items()):
        print(k, v)


if __name__ == "__main__":
    main()
