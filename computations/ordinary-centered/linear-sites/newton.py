"""Independent signed logarithmic derivatives from the untransposed mixed formula."""
from collections import Counter
from functools import lru_cache
from math import factorial


@lru_cache(None)
def cycles(n, limit=1):
    if n == 0:
        return ((),)
    return tuple((i,)+v for i in range(limit, n+1) for v in cycles(n-i, i))


@lru_cache(None)
def h(i, l, twist):
    # Return a Laurent coefficient table in the SL(2) variable.
    # Apply p_k -> (-1)^(k-1) p_k(Sym^2) to h_i[p_l] when twisted.
    out = Counter()
    for parts in cycles(i):
        denom = 1
        for n, e in Counter(parts).items():
            denom *= n**e*factorial(e)
        terms = Counter({0: factorial(i)//denom})
        for n in parts:
            k = l*n
            nxt = Counter()
            for t, a in terms.items():
                for x in ((-2, 0, 2) if twist else (-1, 1)):
                    nxt[t+x*k] += a*((-1)**(k-1) if twist else 1)
            terms = nxt
        out.update(terms)
    assert all(v % factorial(i) == 0 for v in out.values())
    return {t: a//factorial(i) for t, a in out.items() if a}


def derivative(cap, top, sites):
    # Defect plus W degree is strictly positive after omitting
    # all empty sites and the pure linear Cauchy factor.
    L = Counter()
    if sites:
        for i in range(1, cap+2):
            for j in range(int(i == 1), min(i+1, top)+1):
                m = i-1+j
                for l in range(1, cap//m+1):
                    if l*j > top:
                        break
                    for t, a in h(i, l, True).items():
                        for u, b in h(i+1-j, l, False).items():
                            L[m*l, j*l, t+u] += m*(-1)**(l-1)*a*b
    else:
        # Original product (1-q*X_i*Z_j) over relations, before
        # Cauchy complementation. Z consists of two old and one W letter.
        for j in range(2):
            for l in range(1, cap//(1+j)+1):
                for t, a in h(1, l, True).items():
                    for u, b in h(1-j, l, False).items():
                        L[(1+j)*l, j*l, t+u] -= (1+j)*a*b
    return L


def exponential(logder, cap, top):
    table = [Counter({(0, 0): 1})]
    for n in range(1, cap+1):
        row = Counter()
        for (m, j, t), a in logder.items():
            if m <= n and j <= top:
                for (s, u), b in table[n-m].items():
                    if j+s <= top:
                        row[j+s, t+u] += a*b
        assert all(a % n == 0 for a in row.values())
        table.append({k: a//n for k, a in row.items() if a})
    return table


def mixed(L, E):
    cap = L+E+2
    site, eq = (exponential(derivative(cap, E, q), cap, E) for q in (True, False))

    @lru_cache(None)
    def product(degree, w, h0):
        if degree < 0 or w < 0:
            return 0
        return sum(c*eq[degree-n].get((w-i, h0-x), 0)
                   for n in range(degree+1) for (i, x), c in site[n].items())

    # Empty exterior product on x, x^{-1}, z. Multiply the two
    # cross Weyl factors and the binary Weyl factor independently.
    def extract(degree, w, h0):
        factors = [(-1, 0, 1, 1), (-1, 0, -1, 1), (0, 1, 0, 1),
                   (1, 1, -1, -1), (1, 1, 1, -1), (0, 0, -2, -1)]
        terms = Counter({(degree, w, h0): 1})
        for n, j, t, c in factors:
            for (v, z, x), a in terms.copy().items():
                terms[v-n, z-j, x-t] += c*a
        return sum(a*product(*key) for key, a in terms.items())
    return extract(L+E, E, 0)


if __name__ == "__main__":
    for i in range(4, 13):
        assert not h(i, 1, True)
    for L, E, expected in [(8, 4, 19352), (10, 4, 33312), (16, 12, 199064406)]:
        result = mixed(L, E)
        print("defect W S", L, E, result)
        assert result == expected
