"""Independent small-dimensional Schur and support checks for both notes."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement as cwr, permutations, product


def mons(n, degree):
    for positions in cwr(range(n), degree):
        yield tuple(positions.count(i) for i in range(n))


@lru_cache(None)
def character(n, outer, inner):
    # Newton's recursion m h_m = sum_i p_i h_{m-i}.
    layers = [{(0,) * n: 1}]
    base = list(mons(n, inner))
    for k in range(1, outer + 1):
        layer = Counter()
        for i in range(1, k + 1):
            for alpha in base:
                delta = [i * x for x in alpha]
                for beta, mult in layers[k - i].items():
                    layer[tuple(x + y for x, y in zip(beta, delta))] += mult
        assert all(val % k == 0 for val in layer.values())
        layers.append({key: val // k for key, val in layer.items()})
    return layers[-1]


@lru_cache(None)
def schur(n, outer, inner):
    weights = character(n, outer, inner)
    coeff = {}
    signed = [(p, (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n)))
              for p in permutations(range(n))]
    for part in weights:
        if part != tuple(sorted(part, reverse=True)):
            continue
        val = sum(sgn * weights.get(tuple(part[i] - i + p[i] for i in range(n)), 0)
                  for p, sgn in signed)
        assert val >= 0
        if val:
            coeff[part] = val
    return coeff


def charts(shape, maximum):
    if not shape:
        yield (), ()
    elif maximum:
        for odd, n, tail in [(0, shape[0], shape[1:]), (1, len(shape), tuple(x - 1 for x in shape if x > 1))]:
            for rest, cnt in charts(tail, maximum - 1):
                yield (odd,) + rest, (n,) + cnt


@lru_cache(None)
def prices(n):
    return [((3,) + tuple(reversed(center)) + (0,)) for center in cwr(range(4), n - 2)]


@lru_cache(None)
def types(word, degree):
    return [(row, sum(x * y for x, y in zip(word, row)) % 2)
            for row in mons(len(word), degree)
            if all(k <= 1 for k, odd in zip(row, word) if odd)]


def dot(p, row):
    return sum(i * j for i, j in zip(p, row))


@lru_cache(None)
def supports(word, degree, slots, parity):
    values = []
    for price in prices(len(word)):
        repeat = []
        unique = []
        for row, odd in types(word, degree):
            (unique if (odd + parity) % 2 else repeat).append(dot(price, row))
        if repeat:
            unique += [max(repeat)] * slots
        unique.sort(reverse=True)
        values.append(sum(unique[:slots]) if len(unique) >= slots else -10**9)
    return values


def test():
    cnt = Counter()
    for a in range(2, 5):
        for b in range(a + 1, 7):
            ss, tt = schur(a, a, b), schur(a, b, a)
            for lam, S in ss.items():
                T = tt.get(lam, 0)
                cnt["positive source shapes"] += 1
                g = b - a
                shape = tuple(i for i in lam if i)
                if len(shape) == a and all(i == 1 for i in lam[2:]):
                    assert S == T
                    cnt["binary exterior family"] += 1
                for word, wt in charts(shape, 6):
                    if len(word) == 1:
                        continue
                    st = supports(word, a, b, 0)
                    for p, bound in zip(prices(len(word)), st):
                        v = dot(p, wt)
                        assert v <= bound
                        if v == bound:
                            assert S == T
                            cnt["original equality prices"] += 1
                        cnt["original comparisons"] += 1
                exception = ((lam == (b,) * a and g in (1, 2)) or
                             (g == 1 and a % 2 == 0 and lam == (a + 2,) * (a - 1) + (2,)))
                if exception:
                    assert S == T == 1
                for q in range(lam[0], min(b + 4, lam[0] + 2)):
                    th = (q,) * g + tuple(q - i for i in reversed(lam) if i < q)
                    for word, wt in charts(th, 6):
                        if len(word) == 1 or (word[0] and wt[0] == b):
                            continue
                        st = supports(word, q - a, b, q % 2)
                        for p, bound in zip(prices(len(word)), st):
                            v = dot(p, wt)
                            assert v <= bound
                            if v == bound:
                                assert exception, (a, b, lam, q, word, wt, p)
                                cnt["complement equality prices"] += 1
                            cnt["complement comparisons"] += 1
    print("Schur and sorted support checks", dict(sorted(cnt.items())), flush=True)


def inclusion():
    n = 0
    for a in range(2, 6):
        for b in range(a + 1, 8):
            for word in product((0, 1), repeat=5):
                for hs, ht in zip(supports(word, b, a, 0), supports(word, a, b, 0)):
                    assert hs <= ht
                    n += 1
    print("Direct original Newton inclusion checks", n)


if __name__ == "__main__":
    test()
    inclusion()
