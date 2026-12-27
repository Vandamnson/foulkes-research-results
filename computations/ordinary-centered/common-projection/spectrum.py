"""Apply the labelled transfer recursion to explicit highest vectors.

No coefficient extraction in q is used. Each minor is specified by
its row set and always uses the initial columns of W.
"""
from functools import cache
from itertools import permutations, product
from math import factorial, prod
from random import Random

assert __debug__


def sign(perm):
    return (-1)**sum(x > y for j, x in enumerate(perm) for y in perm[j+1:])


def example(a, heights, rng):
    # The target highest vector is a product of minors of [x W].
    # Before adjoining x, the W-minors have the indicated heights.
    assert len(heights) == a and list(heights) == sorted(heights, reverse=True)
    d = a-1
    assert max(heights) < d
    x = [rng.randrange(1, 9) for _ in range(d)]
    W = [[rng.randrange(-7, 8) for _ in range(max(heights))] for _ in range(d)]

    @cache
    def minor(rows):
        return sum(sign(p)*prod(W[i][j] for j, i in enumerate(p)) for p in permutations(rows))

    @cache
    def recursion(labels, factors):
        if not labels:
            return prod(minor(rows) for rows in factors)
        i = labels[0]
        answer = len(labels)*x[i]*recursion(labels[1:], factors)
        # The infinitesimal action W_i dot partial_{W_j} replaces
        # row j by row i in a single minor, with the sorting sign.
        for k, rows in enumerate(factors):
            for u, j in enumerate(rows):
                if j != i and i in rows:
                    continue
                new = rows[:u]+(i,)+rows[u+1:]
                term = tuple(sorted(factors[:k]+(tuple(sorted(new)),)+factors[k+1:]))
                answer -= sign(new)*x[j]*recursion(labels[1:], term)
        return answer

    value = 0
    for chosen in product(*(range(h+1) for h in heights)):
        factors = tuple(sorted(tuple(j for j in range(h+1) if j != i)
                               for h, i in zip(heights, chosen) if h))
        value += (-1)**sum(chosen)*recursion(tuple(sorted(chosen)), factors)
    expected = prod(sum((-1)**i*x[i]*minor(tuple(j for j in range(h+1) if j != i))
                        for i in range(h+1)) for h in heights)
    scalar = prod(a-i+h for i, h in enumerate(heights))
    assert value == scalar*expected
    original = tuple(sorted(tuple(range(h)) for h in heights if h))
    excluded = recursion((0,)*a, original)
    if not expected or not prod(minor(v) for v in original):
        return False  # Avoid vacuous zero evaluations.
    assert excluded == 0 if original else excluded == factorial(a)*x[0]**a
    print("a =", a, "heights =", heights, "multiplier =", scalar,
          "top product =", "killed" if original else "retained")
    recursion.cache_clear()
    minor.cache_clear()
    return True


if __name__ == "__main__":
    rng = Random(835)
    for heights in [(0,)*5, (1, 1, 1, 0, 0), (3, 2, 2, 1, 0), (3, 3, 2, 2, 2, 1),
                    (5, 5, 1, 1, 1, 1, 1), (3, 2, 1, 1, 1, 0, 0)]:
        assert any(example(len(heights), heights, rng) for _ in range(10))
