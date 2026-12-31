"""Independent exact character checks on the low binary calculation.

Only Python 3.11+ and the standard library are needed. Run with assertions.
Use four X letters, two Z letters and two Y letters. Compare Pieri
multiplication on the source with the proposed torus expression, then
check the inward weight shift on two-letter Y Schur multiplicities.
The small examples test the algebra, not the asymptotic degree hypotheses.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations_with_replacement, product


@cache
def exps(n, r):
    if r == 1:
        return [(n,)]
    return [(i, *x) for i in range(n + 1) for x in exps(n - i, r - 1)]


# Store a four-letter X monomial followed by the exponent of the first Y letter.
# The total Y degree is known separately.
one = {(0, 0, 0, 0, 0): 1}


def multiply(A, B):
    C = Counter()
    for (i, j, k, l, t), a in A.items():
        for (I, J, K, L, T), b in B.items():
            C[i+I, j+J, k+K, l+L, t+T] += a * b
    return C


def power_of_basis(basis, n):
    if n == 0:
        return one
    C = Counter()
    for word in combinations_with_replacement(basis, n):
        C[tuple(map(sum, zip(*word)))] += 1
    return C


@cache
def high(i, j, n):
    return power_of_basis([(*x, t) for x in exps(i, 4) for t in range(j+1)], n)


@cache
def singleton(l, split):
    # For split=True put z^(2-u) at +1, then add one per singleton later.
    basis = [(2-u, 0, z1, z2, t)
             for u in (range(3) if split else (2,))
             for z1, z2 in exps(u, 2) for t in range(2)]
    return power_of_basis(basis, l)


def sign_and_sort(word):
    if len(set(word)) != len(word):
        return 0, ()
    inv = sum(x < y for j, y in enumerate(word) for x in word[:j])
    return (-1)**inv, tuple(sorted(word, reverse=True))


def schur_times_monomials(label, A):
    """Weyl's alternant gives the Schur multiplication with an X character."""
    base = tuple(label[i] + 3-i for i in range(4))
    for x, n in A.items():
        sign, sorted_word = sign_and_sort(tuple(i+j for i, j in zip(base, x)))
        if sign:
            yield tuple(v - 3 + j for j, v in enumerate(sorted_word)), x[4], sign * n


def z_to_schur(A):
    # Schur extraction in the two Z letters, leaving binary weight and Y.
    R = Counter()
    for (i, j, k, l, t), n in A.items():
        if k >= l:
            R[(k, l), i-j, t] += n
        if k >= l + 2:
            R[(k-1, l+1), i-j, t] -= n
    return R


def y_to_schur(A, v):
    B = Counter()
    for (label, t), n in A.items():
        if 2*t >= v:
            B[label, t] += n
        if 2*t >= v+2:
            B[label, t-1] -= n
    assert all(x >= 0 for x in B.values())
    return +B


def pieri(A, M, c):
    # A key is (partition, Y1 exponent), with all partitions padded to length 4.
    B = Counter()
    for (label, t), n in A.items():
        if n == 0:
            continue
        assert n > 0
        d = sum(label) + M
        for tail in product(*(range(y, x+1) for x,y in zip(label, label[1:]))):
            first = d - sum(tail)
            if label[0] <= first <= c:
                B[(first,*tail), t] += n
    return B


def source(R, g, l, e, M, c):
    if g == 1:
        S = z_to_schur(singleton(l, False))
        base = [((e, *nu, 0), t, n) for (nu,h,t),n in S.items() if n]
    else:
        base = [((0, 0, 0, 0), 0, 1)]
    low = Counter()
    for alpha, t, n in base:
        for rho, y, m in schur_times_monomials(alpha, R):
            low[rho, y+t] += n * m
    assert all(n >= 0 for n in low.values())
    for _ in range(g):
        low = pieri(low, M, c)
    return +low


def torus(R, g, l, r, n, q, sigma, size, c, moved):
    # Recompute directly from torus monomials, without Pieri or X Schur extraction.
    F = z_to_schur(multiply(R, singleton(l, True)))
    assert all(x >= 0 for x in F.values())
    shifts = l + q + (sigma if moved else n + 2) if g == 1 else 0
    ans = Counter()
    for (tail, w, t), mult in F.items():
        if not mult:
            continue
        total = size - sum(tail)
        for first in range((total+1)//2, c+1):
            second = total - first
            if second < tail[0]:
                continue
            delta = first - second
            desired = -(w + shifts)
            if abs(desired) <= delta and (desired-delta) % 2 == 0:
                ans[(first, second, *tail),t] += mult
    return +ans


def check(g, ordinary, l, J, residual, r):
    d = 2-g
    q = 1
    n = len(ordinary)
    D = J + g if residual else J-d
    assert min(i-d for i in ordinary) >= 2 and (g == 1 or l == 0)
    R = high(J, D, 1)
    for i, mult in Counter(ordinary).items():
        R = multiply(R, high(i, i-d, mult))
    a = 48
    c = a + 2
    M = c-r
    e = a-r-n-l-q
    assert e > 2*l+sum(ordinary)+J
    v = l + sum(ordinary)-n*d + D
    size = g*M + (e+2*l if g == 1 else 0) + sum(ordinary) + J
    sigma = sum(1 if i+g == 6 else -1 for i in ordinary)
    raw = y_to_schur(source(R,g,l,e,M,c),v)
    direct = y_to_schur(torus(R,g,l,r,n,q,sigma,size,c,False),v)
    moved = y_to_schur(torus(R,g,l,r,n,q,sigma,size,c,True),v)
    # All intermediate lengths up to four and all singleton labels occur here.
    assert raw == direct, (raw-direct,direct-raw)
    assert not (raw-moved)
    print("g",g,"ordinary",ordinary,"l",l,"special",J,
          "residual",int(residual),"r",r,"nonzero",len(raw),
          "Pieri / shifted",sum(raw.values()),sum(moved.values()))
    return len(raw), sum(raw.values()), sum(moved.values())


def main():
    totals = []
    for g in (1,2):
        for ordinary in ([(3,), (3,3), (3,5)] if g == 1 else [(2,), (2,2), (2,4)]):
            for l in (range(3) if g == 1 else (0,)):
                for J,residual,r in ((3,False,5), (4,True,9)):
                    totals.append(check(g,ordinary,l,J,residual,r))
    print("cases",len(totals),"totals",tuple(map(sum,zip(*totals))))


if __name__ == "__main__":
    main()
