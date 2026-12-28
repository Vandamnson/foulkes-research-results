"""Marked partitions, the projection to a binary multiplicity, and the injection."""
from collections import Counter
from itertools import combinations
from math import comb
from correction import clean, add, split, parameters
from character import K, partial, coeff, hw


def level(r, B, beta):
    return B+(3*(r-1)+beta)//2


def bound(r, a):
    return 2*a-1 if r == 3 else 2*a+comb(r-2, 2)+1


def polynomials(n, c, h, t, M):
    # F using a tagged maximum A, plus t-1 marks strictly below it.
    from kernels import G, mul
    f = Counter()
    if n-M >= t:
        for A in range(h+t-1, c+1):
            offset = A+(t-1)*h+comb(t-1, 2)
            v = mul(G(A-h-t+1, t-1), G(n-M-t, A))
            for i, w in enumerate(v):
                f[offset+i] += w
    return f


def partitions(cap, l):
    yield ()
    if l:
        for v in range(1, cap+1):
            for u in partitions(v, l-1):
                yield (v,)+u


def check_marks(a, b, r, data):
    h, t, M, beta = data
    if a-M < t:
        return 0
    seen = set()
    n = 0
    # For the part exclusive to the source, examine every tuple in range.
    for u in partitions(b, a-M):
        if not u or u[0] <= a or sum(u) > level(r, bound(r, a), beta):
            continue
        for marks in combinations(sorted({i for i in u if h <= i < u[0]}), t-1):
            A = u[0]
            assert len(u) == 1 or u[1] <= a-1
            H = A-M
            v = list(u[1:])+[h-1, M-h+1]
            assert len(v) <= H
            v += [0]*(H-len(v))
            w = tuple(sorted((i+1 for i in v), reverse=True))
            tags = tuple(i+1 for i in marks)
            assert len(w) > a-M and len(w) <= b-M
            assert w[0] <= a and sum(w) == sum(u)
            assert min(i for i in w if i >= h) == h
            assert set(tags) <= set(w) and h not in tags
            key = (w, tags)
            assert key not in seen
            seen.add(key)
            n += 1
    return n


def main():
    counts = Counter()
    for r in range(3, 9):
        for a in range(2*r, 2*r+5):
            for b in range(a+1, a+6):
                left, right = split(r, b, a), split(r, a, b)
                for i, data in enumerate(parameters(r)):
                    h, t, M, beta = data
                    top = level(r, bound(r, a), beta)
                    assert top <= 2*a+h*max(0, t-2)+comb(max(0, t-2), 2)
                    assert top < M*a+beta+1+comb(t, 2)
                    l = polynomials(b, a, h, t, M)
                    u = polynomials(a, b, h, t, M)
                    v = hw(clean(add(left[i], right[i], -1)))
                    for B in range(3, (a*b-3*(r-1))//2+1):
                        j = level(r, B, beta)
                        rev = a*b+beta+1-j
                        ans = l[j]-u[j]-l[rev]+u[rev]
                        assert v.get(a*b-3*(r-1)-2*B, 0) == ans
                        if B <= bound(r, a):
                            assert ans == l[j]-u[j] and ans >= 0
                            counts["head inequalities"] += 1
                        counts["coefficient identities"] += 1
                    if a <= 12:
                        counts["tagged inputs requiring the injection"] += check_marks(a, b, r, data)
                if r <= 5 and a <= 12 and b % 2 == a % 2:
                    nu = (3,)*(r-1)
                    direct = hw(clean(add(K(b, a, nu), K(a, b, nu), -1)))
                    for B in range(3, min((a*b-sum(nu))//2, bound(r, a))+1):
                        assert direct.get(a*b-sum(nu)-2*B, 0) >= 0
                        counts["full ordinary checks"] += 1
            partial.cache_clear()
            coeff.cache_clear()
    for k, v in sorted(counts.items()):
        print(k, v)


if __name__ == "__main__":
    main()
