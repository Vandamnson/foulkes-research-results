"""Check every lowest layer in a grid against ordinary Schur coefficients."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb


def vectors(n, size, cap=None):
    if n == 0:
        if size == 0:
            yield ()
        return
    for d in range(min(size, size if cap is None else cap), -1, -1):
        for rest in vectors(n - 1, size - d, None if cap is None else d):
            yield (d,) + rest


def signed(n):
    for p in permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        yield p, (-1)**inversions


@lru_cache(None)
def weight(m, c, tail):
    """Ordinary h_m[h_c] monomial weights by Newton recursion.

    The exponent of the first variable is determined by homogeneity.
    Permuting any of the remaining variables preserves the weight count.
    """
    if sum(tail) > m*c:
        return 0
    if not tail or tail[0] == 0:
        return 1
    result = 0
    for h in range(1, m + 1):
        for a in product(*(range(min(t//h, c) + 1) for t in tail)):
            if sum(a) <= c:
                nxt = tuple(sorted((t - h*i for t, i in zip(tail, a)), reverse=True))
                result += weight(m - h, c, nxt)
    assert result % m == 0
    return result // m


@lru_cache(None)
def shifts(tail):
    """Ordinary alternant, including the long first row."""
    ans = Counter()
    for p, sign in signed(1 + len(tail)):
        z = tuple(t + p[i] - i for i, t in enumerate(tail, 1))
        if min(z) >= 0:
            ans[tuple(sorted(z, reverse=True))] += sign
    return [(w, v) for w, v in ans.items() if v]


def ordinary(m, c, tail):
    assert m*c - sum(tail) >= tail[0]
    result = sum(s*weight(m, c, w) for w, s in shifts(tail))
    assert result >= 0
    return result


def direct(a, b, L):
    # The theoretical cost bound for the first layer when the second
    # price is not too large. For a larger price and beta_2 > 0 use
    # the same bound by subtracting p_2-(L-1) from the cost.
    stop = comb(L, 2) + a - L + 1
    ans = {}
    checked = 0
    for d in range((a*b - L)//2 + 1):
        shapes = vectors(L-1, d, d) if d <= stop else [(d,) + (0,)*(L-2)]
        for beta in shapes:
            tail = tuple(t+1 for t in beta)
            s, t = ordinary(a, b, tail), ordinary(b, a, tail)
            checked += 1
            if beta[1] == 0:
                assert s == t
            if s != t:
                ans[tuple(i for i in beta if i)] = t-s
    return ans, checked


def dot(p, beta):
    return sum(x*y for x, y in zip(p, beta))


@lru_cache(None)
def leading(a, L, p):
    """Use integer prices in half units, allowing nontrivial tie blocks."""
    n = len(p)
    if p[1] > 2*(L-1):
        beta = (comb(L-1, 2) + a-L+1, 1)
        return dot(p, beta), {beta: 1}, 'binary'
    candidates = [(dot(p, v), v) for j in range(L) for v in vectors(n, j)
                  if dot(p, v) <= 2*(L-1)]
    candidates.sort()
    s = candidates[L-1][0]
    r = p.count(2)
    cost = sum(t for t, _ in candidates[:L]) + 2*(a-L+1)
    if s == 2:
        return cost, {(a-L+2,) + (1,)*(L-2): 1}, 'hook'
    forced = [v for t, v in candidates if t < s]
    tied = [v for t, v in candidates if t == s]
    if s == 2*(L-1):
        tied.remove((L-1,) + (0,)*(n-1))
        kind = 'cap cancellation'
    else:
        kind = 'strict band'
    raw = Counter()
    for choices in combinations(tied, L-len(forced)):
        base = tuple(map(sum, zip(*forced, *choices)))
        for extra in vectors(r, a-L+1):
            z = tuple(x+y for x, y in zip(base, extra + (0,)*(n-r)))
            assert dot(p, z) == cost
            raw[z] += 1
    assert raw
    within = [(perm, sign) for perm, sign in signed(n)
              if all(p[perm[i]] == p[i] for i in range(n))]
    result = {}
    for beta in raw:
        if tuple(sorted(beta, reverse=True)) != beta:
            continue
        mult = sum(sign*raw[tuple(x+j-i for i, (x, j) in enumerate(zip(beta, perm)))]
                   for perm, sign in within)
        assert mult >= 0
        if mult:
            key = tuple(i for i in beta if i)
            assert len(key) <= L-1
            result[key] = mult
    assert result
    return cost, result, kind


def run():
    counts = Counter()
    tests = 0
    for L in range(3, 7):
        for a in range(L, min(7, L+2)+1):
            for b in (a+1, a+3):
                D, n = direct(a, b, L)
                tests += n
                for r in range(2, L):
                    support = [(beta, d) for beta, d in D.items() if len(beta) <= r]
                    for rest in combinations_with_replacement(range(2, 2*L+1), r-1):
                        p = (2,) + rest
                        price, pred, kind = leading(a, L, p)
                        low = min(dot(p, z) for z, _ in support)
                        actual = {z: d for z, d in support if dot(p, z) == low}
                        assert price == low and pred == actual, (a, b, L, p, pred, actual)
                        counts[kind] += 1
        print('Height', L, 'complete', flush=True)
        weight.cache_clear()
    print('Ordinary coefficient pairs', tests)
    print('Minimum prices and all leading coefficients', sum(counts.values()))
    print(dict(sorted(counts.items())))


if __name__ == '__main__':
    run()
