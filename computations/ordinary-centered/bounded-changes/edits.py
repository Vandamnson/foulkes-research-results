"""Direct rank-two checks with nilpotents at ordinary slots and optional centers."""

from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod


def orientations(edges):
    """The chosen endpoint in each edge supplies y. Its mate supplies x."""
    for bits in product((0, 1), repeat=len(edges)):
        y = tuple(edge[bit] for edge, bit in zip(edges, bits))
        # Each factor here is y_i x_j - x_i y_j.
        yield y, (-1)**sum(bits)


def coefficient_table(edges, size):
    # The x powers follow from the y powers and the column degrees.
    table = defaultdict(int)
    for y, sign in orientations(edges):
        table[tuple(y.count(i) for i in range(size))] += sign
    return table


def sliced_witness(edges, exponents, coefficient, b, centers):
    """Find a single nonzero term in the divided derivative."""
    size = len(exponents)
    removed = tuple(0 if i in centers else (d // b)*b
                    for i, d in enumerate(exponents))
    assert all(i in centers or d-removed[i] < b
               for i, d in enumerate(exponents))
    if not any(removed):
        return 0
    slices = defaultdict(int)
    for y, sign in orientations(edges):
        if tuple(y.count(i) for i in range(size)) != exponents:
            continue
        choices = [combinations([j for j, letter in enumerate(y) if letter == i], n)
                   for i, n in enumerate(removed)]
        for pattern in product(*choices):
            slices[pattern] += sign
    multiplier = prod(comb(d, n) for d, n in zip(exponents, removed))
    assert sum(slices.values()) == multiplier*coefficient
    pattern = next(p for p, value in slices.items() if value)
    new_edges = [list(edge) for edge in edges]
    extra = 0
    for i, chosen in enumerate(pattern):
        for j in chosen:
            edge = new_edges[j]
            edge[edge.index(i)] = size + extra
            extra += 1
    assert extra == sum(removed)
    target = tuple(d-n for d, n in zip(exponents, removed)) + (1,)*extra
    assert coefficient_table(new_edges, size+extra)[target] == slices[pattern]
    # Repetition with the centers shared preserves this coefficient as a
    # power in the polynomial ring on the center variables. Check two copies
    # with at most one center, where its y degree is already determined.
    if len(centers) <= 1 and len(edges) <= 4:
        n = size+extra
        order = [i for i in range(n) if i not in centers]
        second = {i: n+j for j, i in enumerate(order)}
        both = new_edges + [[second.get(i, i) for i in edge] for edge in new_edges]
        pair_target = tuple((2 if i in centers else 1)*v for i, v in enumerate(target))
        pair_target += tuple(target[i] for i in order)
        assert coefficient_table(both, n+len(order))[pair_target] == slices[pattern]**2
    return extra


def check():
    size = 4
    cases = [(2, 2, 0), (2, 2, 1), (2, 3, 0), (3, 2, 0), (3, 2, 1)]
    stats = {c: [0, 0, 0] for c in cases}
    total = cancelled = 0
    for k in (*range(1, 8), 10):
        samples = combinations_with_replacement(list(combinations(range(size), 2)), k)
        if k == 10:
            samples = [((0, 1),)*5 + ((2, 3),)*5]
        for edges in samples:
            total += 1
            table = coefficient_table(edges, size)
            cancelled += sum(v == 0 for v in table.values())
            for case in cases:
                b, a, p = case
                options = [(sum(d//b for i, d in enumerate(e) if i not in A), e, A)
                           for e, v in table.items() if v
                           for A in combinations(range(size), p)]
                distance, e, A = min(options)
                if distance >= a:
                    continue
                count = sliced_witness(edges, e, table[e], b, A)
                assert count == b*distance <= b*(a-1)
                row = stats[case]
                row[0] += 1
                row[1] += count > 0
                row[2] = max(row[2], count)
    print("bracket products", total, "fully cancelled coefficients", cancelled)
    assert cancelled
    for case, row in stats.items():
        print("b, a, centers", case, "survive, need edits in this test, largest edit count", row)
    assert all(row[1] for row in stats.values())


if __name__ == "__main__":
    check()
