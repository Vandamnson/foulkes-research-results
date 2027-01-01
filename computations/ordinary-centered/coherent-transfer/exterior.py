"""Exact sparse rank tests for the transfer lemma and site operations of Transfer.md.

All vectors are exterior polynomials in site-major order.  Each trial uses
a collection of products of a determinant and ordinary basis wedges.  The
calculations use integers and exact Gaussian elimination over the rationals.
"""

from collections import defaultdict
from functools import reduce
from itertools import combinations
from math import gcd
from random import Random

assert __debug__


def combine(items):
    out = defaultdict(int)
    for key, value in items:
        out[key] += value
    return {k: v for k, v in out.items() if v}


def wedge_bit(key, index):
    bit = 1 << index
    if bit & key:
        return key, 0
    return key | bit, (-1) ** ((key & (bit - 1)).bit_count())


def replace_bit(key, source, target):
    bit = 1 << source
    assert bit & key
    dest, sign = wedge_bit(key ^ bit, target)
    return dest, sign * (-1) ** ((key & (bit - 1)).bit_count())


def primitive(vec):
    if not vec:
        return {}
    scale = reduce(gcd, vec.values())
    if vec[min(vec)] < 0:
        scale = -scale
    return {k: v // scale for k, v in vec.items()}


def add_multiple(x, a, y, b):
    return combine([(k, v * a) for k, v in x.items()] +
                   [(k, v * b) for k, v in y.items()])


class Rank:
    def __init__(self):
        self.basis = {}

    def add(self, vec):
        while vec:
            key = min(vec)
            if key not in self.basis:
                self.basis[key] = primitive(vec)
                break
            prev = self.basis[key]
            vec = primitive(add_multiple(vec, prev[key], prev, -vec[key]))

    def __len__(self):
        return len(self.basis)


def exercise(q, high, num_single, r, b, trials):
    """Site 0 is v and site 1 is c.  Initially c is empty.

    The next high sites receive positive occupancy restrictions.  A final
    num_single raw sites are projected to singletons and collapsed to c.
    The first high site may be removed with all its generators.
    """
    positive = tuple(range(2, 2 + high))
    single = tuple(range(2 + high, 2 + high + num_single))
    outside = positive + single
    target = r + num_single - b
    m = q - target
    assert 0 <= b <= min(r, num_single) and m >= 1
    low_mask = (1 << q) - 1

    def mask(key, site):
        return (key >> (site * q)) & low_mask

    def degree(key, site):
        return mask(key, site).bit_count()

    def transfer(vec, sources, dest=0):
        terms = []
        for key, value in vec.items():
            for site in sources:
                positions = mask(key, site) & ~mask(key, dest)
                while positions:
                    j = (positions & -positions).bit_length() - 1
                    positions ^= 1 << j
                    out, sign = replace_bit(key, site * q + j, dest * q + j)
                    terms.append((out, value * sign))
        return combine(terms)

    def power(vec, sources, n, dest=0):
        for _ in range(n):
            vec = transfer(vec, sources, dest)
        return vec

    def make(seed):
        x = {seed: 1}
        for col in reversed(range(q)):
            terms = []
            for k, a in x.items():
                for site in outside:
                    new, sign = wedge_bit(k, q * site + col)
                    if sign:
                        terms.append((new, sign * a))
            x = combine(terms)
        x = {k: a for k, a in x.items() if all(degree(k, i) == 1 for i in single)}
        for label in single:
            x = transfer(x, [label], 1)
        # Reach weight (target,b), then take the active GL2 highest projection.
        x = power(x, [1], num_single - b)
        y = dict(x)
        f = target - b
        for j in range(1, b + 1):
            component = power(power(x, [1], j), [0], j, 1)
            y = add_multiple(y, j * (f + 1 + j), component, (-1) ** j)
        assert not transfer(y, [1])
        assert all((degree(k, 0), degree(k, 1)) == (target, b) for k in y)
        return primitive(y)

    def occupancy(x, labels):
        return {k: a for k, a in x.items()
                if all(degree(k, i) >= (2 if i == positive[-1] else 1) for i in labels)}

    def remove(x, t):
        if t == 0:
            return x
        subset = {k: a for k, a in x.items() if degree(k, positive[0]) == t}
        return power(subset, [positive[0]], t)

    ranks = [(Rank(), Rank()) for t in range(min(2, m) + 1)]
    n_selected = 0
    rng = Random(100000 * q + 10000 * high + 1000 * num_single + 10 * r + b)
    def seeds():
        if trials is None:
            # The last outside site is unnecessary modulo the direction
            # already present in every column of the determinant.
            for columns in combinations(range(q), r):
                marker = sum(1 << j for j in columns)
                for subset in range(1 << (q * (len(outside) - 1))):
                    yield marker + (subset << (2 * q))
            return
        for _ in range(trials):
            marker = sum(1 << c for c in rng.sample(range(q), r))
            choices = [q * i + j for i in positive for j in range(q)]
            if not single:
                choices = choices[q:]
            amount = rng.randint(max(0, high + 1 + num_single - q),
                                 min(len(choices), 2 * high + num_single + 1))
            seed = marker + sum(1 << bit for bit in rng.sample(choices, amount))
            for i in single[:-1]:
                if rng.randrange(2):
                    seed += 1 << (q * i + rng.randrange(q))
            yield seed

    for seed in seeds():
        x = make(seed)
        y = occupancy(x, positive)
        if not y:
            continue
        n_selected += 1
        for t, (before, after) in enumerate(ranks):
            labels = positive if t == 0 else positive[1:]
            z = remove(y, t)
            assert z == occupancy(remove(x, t), labels)
            assert not transfer(z, [1])
            image = power(z, labels, m - t)
            assert all(degree(k, 0) == q for k in image)
            before.add(z)
            after.add(image)
            assert len(before) == len(after)
    values = [len(before) for before, _ in ranks]
    assert sum(values) > 0
    return n_selected, values


def main():
    exhaustive = [(2, 3, 0, 1, 0), (2, 3, 1, 1, 1), (3, 3, 0, 1, 0),
                  (3, 2, 1, 1, 1), (3, 2, 1, 1, 0), (3, 2, 2, 1, 1),
                  (3, 2, 2, 2, 2)]
    cases = [(3, 3, 0, 1, 0), (3, 3, 1, 1, 1), (3, 3, 1, 1, 0),
             (4, 3, 0, 2, 0), (4, 3, 1, 2, 1), (4, 3, 1, 2, 0),
             (4, 3, 2, 2, 2), (4, 3, 2, 2, 1), (4, 3, 3, 2, 2),
             (5, 2, 1, 2, 1), (5, 2, 2, 2, 2), (5, 2, 2, 2, 1)]
    trials = 180
    print("q H l r b, nonzero inputs, matching ranks before and after (t=0,1,2 as allowed)")
    print("Exhaustive determinant inputs modulo their common direction")
    for case in exhaustive:
        n, ranks = exercise(*case, None)
        print(*case, n, *ranks)
    print("Deterministic samples, 180 inputs per case")
    for case in cases:
        n, ranks = exercise(*case, trials)
        print(*case, n, *ranks)


if __name__ == "__main__":
    main()
