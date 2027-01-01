"""Small exact comparisons for the two mixed multiplicity bounds."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from pathlib import Path
from runpy import run_path

ordinary = run_path(str(Path(__file__).resolve().parents[1] /
                        "linear-output" / "characters.py"))["pleth"]


def parts(m, n, cap):
    if n == 0:
        if m == 0:
            yield ()
        return
    for x in range((m+n-1)//n, min(m-n+1, cap)+1):
        if x:
            for t in parts(m-x, n-1, x):
                yield (x,) + t


@lru_cache(None)
def coefficients(shape, order, degree):
    """Adjoint to multiplication by h_degree(x_i^order).

    On an alternant subtract the chosen exponents and reorder. Here we
    enumerate all decrements with the required sum, including cancelling
    terms. Use this for the two independent alphabets.
    """
    seq = tuple(x+len(shape)-i-1 for i, x in enumerate(shape))
    data = Counter()

    def visit(prefix, amount):
        i = len(prefix)
        if i == len(seq):
            if amount == 0:
                powers = sorted(prefix, reverse=True)
                result = tuple(x-len(shape)+j+1 for j, x in enumerate(powers)
                               if x > len(shape)-j-1)
                inv = sum(x < y for j, x in enumerate(prefix) for y in prefix[j+1:])
                data[result] += (-1)**inv
            return
        for d in range(min(amount, seq[i]//order)+1):
            y = seq[i]-order*d
            if y not in prefix:
                visit(prefix+(y,), amount-d)
    visit((), degree)
    return tuple((v, k) for v, k in data.items() if k)


@lru_cache(None)
def mixed(n, top, bot, diff, cutoff, odd):
    if not n:
        return int(not (top or bot))
    assert sum(top)-sum(bot) == n*diff
    if len(top) > n or len(bot) > n or sum(bot) > n*(cutoff-1):
        return 0
    total = 0
    for j in range(1, n+1):
        for d in range(max(0, -diff), min(cutoff, sum(bot)//j+1)):
            for x, u in coefficients(top, j, d+diff):
                for y, v in coefficients(bot, j, d):
                    total += ((-1)**((j-1)*odd) * u * v *
                              mixed(n-j, x, y, diff, cutoff, odd))
    assert total >= 0 and total % n == 0
    return total//n


def remove(shape, L):
    # One bottom box per selected column.
    return tuple(x for i, h in enumerate(shape)
                 if (x := max(min(h, shape[0]-L),
                               shape[i+1] if i+1 < len(shape) else 0)))


def compare():
    cases = hits = both = 0
    by_sign = Counter()
    example = {}
    for a in range(3, 8):
        for g in range(1, 3):
            b = a+g
            for s in (-1, 0, 1, 2):
                c = a-s
                u = g+s
                for p, r in product((1, 2, 3), (0, 1, 2)):
                    f = p+1
                    if p+r > a or f >= b:
                        continue
                    for old in combinations_with_replacement(range(1, c+1), r):
                        w = old[::-1]
                        beta = (c,)*g+w
                        for alpha in parts(a*u+sum(w), p, a*b):
                            for D in range(max(1, -s), 5):
                                L = f*D+(c % 2)*f*(f-1)//2
                                if L > c or L+f*s > alpha[0]:
                                    continue
                                ap, eta = remove(alpha, L+f*s), remove(beta, L)
                                low = mixed(b-f, ap, eta, s, D, c % 2)
                                shape = (tuple(c+x for x in alpha)+(c,)*(a-p-r)
                                         +tuple(c-x for x in old if x != c))
                                assert sum(shape) == a*b
                                S = ordinary(a, b, shape, False)
                                T = ordinary(b, a, shape, False)
                                up = mixed(a, alpha, w, u, sum(w)+1, c % 2)
                                assert S <= up and T >= low
                                cases += 1
                                hits += low > 0
                                both += S > 0 and low > 0
                                if low:
                                    by_sign[c % 2] += 1
                                    key = (c % 2, s)
                                    if key not in example or example[key][-1] < low:
                                        example[key] = (a, b, c, shape, D, S, up, T, low)
    print("Instances, positive lower bounds, also positive source", cases, hits, both)
    print("Positive lower bounds by twist", by_sign[0], by_sign[1])
    assert all(by_sign[i] > 0 for i in (0, 1))
    for k in sorted(example):
        print("a b c shape D S upper T lower", *example[k])


if __name__ == "__main__":
    compare()
