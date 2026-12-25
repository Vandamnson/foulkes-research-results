"""Evaluation on three factors and generation at later degrees."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, permutations, product

P = 10009
assert all(P % d for d in range(2, 101))


def forms(t):
    return [(i, j, t - i - j) for i in range(t + 1)
            for j in range(t + 1 - i)]


def ranks(columns, rows):
    # Sparse column reduction, independently at each weight on the letters.
    basis = defaultdict(dict)
    total = 0
    for col in columns:
        total += 1
        v = {i: c % P for i, c in col.items() if c % P}
        blocks = {tuple(map(sum, zip(*triple))) for triple in v}
        assert len(blocks) == 1
        B = basis[blocks.pop()]
        while v:
            j = min(v)
            if j not in B:
                d = pow(v[j], -1, P)
                B[j] = {i: c * d % P for i, c in v.items()}
                break
            d = v[j]
            for i, c in B[j].items():
                u = (v.get(i, 0) - d * c) % P
                if u:
                    v[i] = u
                else:
                    v.pop(i, None)
    expected = Counter(tuple(map(sum, zip(*v))) for v in rows)
    actual = Counter({w: len(B) for w, B in basis.items()})
    print('columns', total, 'rank', sum(actual.values()), 'rows', sum(expected.values()),
          'weights', len(expected), 'maximum block', max(expected.values()))
    assert actual == expected, (expected - actual).most_common(8)


def add(v, w):
    return tuple(tuple(x + y for x, y in zip(a, b)) for a, b in zip(v, w))


def triples():
    # The ten coefficients of the product of three ternary linear forms.
    for index in combinations_with_replacement(range(3), 3):
        yield tuple(sorted(set(permutations(tuple(
            tuple(int(i == j) for i in range(3)) for j in index)))))


def evaluation(t):
    for multiset in combinations_with_replacement(triples(), t):
        v = Counter({((0, 0, 0),) * 3: 1})
        for terms in multiset:
            w = Counter()
            for u, c in v.items():
                for m in terms:
                    w[add(u, m)] += c
            v = w
        # Coefficient of one representative in each orbit, no summation.
        yield {m: c for m, c in v.items() if tuple(sorted(m)) == m}


def multiply(t):
    for mon in product(forms(t-1), repeat=3):
        for coefficient in triples():
            yield {add(mon, term): 1 for term in coefficient}


if __name__ == '__main__':
    print('symmetric evaluation at 3')
    ranks(evaluation(3), combinations_with_replacement(forms(3), 3))
    print('ordered multiplication at 4')
    ranks(multiply(4), product(forms(4), repeat=3))
