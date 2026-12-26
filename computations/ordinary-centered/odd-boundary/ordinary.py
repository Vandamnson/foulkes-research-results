"""All source coefficients via the Newton recurrence and Weyl alternation."""
from functools import lru_cache
from itertools import permutations
from math import comb, factorial, prod


def shapes(n, k, top):
    if k == 1:
        if 0 <= n <= top:
            yield (n,)
        return
    for i in range((n+k-1)//k, min(top, n)+1):
        for rest in shapes(n-i, k-1, i):
            yield (i,)+rest


def test(a, b, r):
    d = b-a+r
    c = b+r-2
    assert c%2 == 1 and d >= 5
    weights = [u for z in shapes(b, a, b) for u in sorted(set(permutations(z)))]
    assert len(weights) == comb(b+a-1, a-1)
    @lru_cache(None)
    def coeff(w):
        m = sum(w)//b
        if m == 0:
            return 1
        total = 0
        for u in weights:
            if any(x < y for x, y in zip(w, u)):
                continue
            h = min(x//y for x, y in zip(w, u) if y)
            for i in range(1, h+1):
                total += coeff(tuple(sorted(x-i*y for x, y in zip(w, u))))
        assert total % m == 0
        return total//m
    terms = []
    for p in permutations(range(a)):
        sign = (-1)**sum(i > j for h, i in enumerate(p) for j in p[h+1:])
        terms.append((sign, tuple(t-i for i, t in enumerate(p))))
    def char(lam):
        ans = 0
        for sign, shift in terms:
            w = tuple(x+y for x, y in zip(lam, shift))
            if min(w) >= 0:
                ans += sign*coeff(tuple(sorted(w)))
        return ans
    def dim(lam):
        num = prod(lam[i]-lam[j]+j-i for i in range(a) for j in range(i+1, a))
        return num//prod(factorial(i) for i in range(1, a))
    B = comb(2*r-1, r)
    C = comb(2*r, r+1)
    total = 0
    n = forced = pos = tails = 0
    gap = None
    general = rejects = 0
    for lam in shapes(a*b, a, a*b):
        v = char(lam)
        assert v >= 0
        total += v*dim(lam)
        for p in range(b+(1-b%2), b+7, 2):
            M = p-b
            for t in range(1, a+1):
                if lam[a-t] >= p:
                    continue
                general += 1
                A = comb(M+t-1, t-1)
                X = comb(M+t, t-1)
                W = comb(M+t-2, t-1) if M else 0
                cost = sum(abs(p-i) for i in lam[:a-t])
                tail = sum(max(0, i-p-X)+max(0, p-i-W) for i in lam[:a-t])
                if tail > 2*(cost-a+A):
                    rejects += 1
                    assert v == 0
        if lam[a-r] >= c+2:
            continue
        n += 1
        def H(i):
            return sum(max(x-c-i, 0) for x in lam[:a-r])
        Delta = sum(lam[a-r:])
        D = comb(2*r-2, r-1)
        extra = sum(max(c+2-D-x, 0) for x in lam[:a-r])
        slack = 2*(2*H(2)+Delta-a+B-r*d)-H(C+2)-extra
        if slack < 0:
            assert v == 0
            forced += 1
        if v > 0:
            pos += 1
            tails += H(C+2) > 0
            gap = slack if gap is None else min(gap, slack)
    assert total == comb(len(weights)+a-1, a)
    print("other and original widths tested", general, "rejections with repetitions", rejects)
    print("a b r", a, b, r, "eligible forced-zero positive positive-tail min-slack",
          n, forced, pos, tails, gap)


if __name__ == "__main__":
    for data in ((3, 7, 2), (4, 7, 2), (4, 9, 2), (4, 11, 2),
                 (5, 9, 2), (5, 8, 3)):
        test(*data)
