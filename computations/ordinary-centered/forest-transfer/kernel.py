"""Direct coefficient test of the rising factorial kernel, without enumerating orbit types."""
from collections import Counter
from functools import cache
from math import factorial, prod
from probe import partitions, ordered_rows, rank
from obstruction import determinant

assert __debug__
a, b = 3, 5
m = 1000003


def multiply(polynomial, k):
    out = [0]*(len(polynomial)+1)
    for i, c in enumerate(polynomial):
        out[i] += k*c
        out[i+1] += c
    return tuple(out)


@cache
def allocations(row):
    # Color a single ordered row of b distinguishable letters.
    def step(j, left):
        if j == 1:
            if sum(left) <= a:
                yield (left,)
            return
        for v in ordered_rows_up_to(a, left):
            rest = tuple(x-y for x, y in zip(left, v))
            if sum(rest) <= (j-1)*a:
                for tail in step(j-1, rest):
                    yield (v,) + tail
    terms = []
    for blocks in step(b, row):
        weight = prod(factorial(t) for t in row) // prod(factorial(t) for u in blocks for t in u)
        terms.append((blocks, weight))
    return terms


@cache
def ordered_rows_up_to(n, w):
    return tuple(v for i in range(n+1) for v in ordered_rows(i, w))


@cache
def scalar(rows, cols):
    # Ordered source and output. The assignment counts include the color factors.
    if len(rows) == 1:
        if tuple(map(sum, zip(*cols))) != rows[0]:
            return ()
        k = prod(factorial(t) for t in rows[0]) // prod(factorial(t) for u in cols for t in u)
        result = (k,)
        for block in cols:
            for i in range(sum(block)):
                result = multiply(result, i)
        return result
    out = Counter()
    for blocks, weight in allocations(rows[0]):
        rem = tuple(tuple(x-y for x, y in zip(u, v)) for u, v in zip(cols, blocks))
        if min(map(min, rem)) < 0:
            continue
        pol = scalar(rows[1:], tuple(sorted(rem, reverse=True)))
        if not pol:
            continue
        for block in blocks:
            for i in range(sum(block)):
                pol = multiply(pol, i)
        out.update({k: c*weight for k, c in enumerate(pol)})
    return tuple(out[j] for j in range(len(rows)*b+1))


def copies(rows):
    return factorial(len(rows)) // prod(factorial(t) for t in Counter(rows).values())


def symbolic():
    col = ((3, 0, 0),) + ((1, 1, 1),)*4
    result = Counter()
    for rows, c in determinant().items():
        factor = c*copies(rows)*copies(col)
        result.update({k: factor*v for k, v in enumerate(scalar(rows, col))})
    terms = {k:v for k, v in result.items() if v}
    print("witness polynomial by increasing order", dict(sorted(terms.items())))
    assert terms == {9: 4*414720, 10: 12*414720, 11: 9*414720}


@cache
def column_terms(word):
    # At parameter one, the coefficient contributed by a cell is
    # the number of words of the given color counts.
    def step(i, w):
        if i == 1:
            yield (w,)
            return
        for v in ordered_rows_up_to(a, w):
            for rem in step(i-1, tuple(x-y for x, y in zip(w, v))):
                yield (v,)+rem
    return [(table, prod(factorial(sum(u)) for u in table)
                    //prod(factorial(i) for u in table for i in u)) for table in step(a, word)]


@cache
def direct(rows, columns):
    if not columns:
        return int(not any(map(sum, rows)))
    val = 0
    for table, weight in column_terms(columns[0]):
        rem = tuple(tuple(x-y for x, y in zip(u, v)) for u, v in zip(rows, table))
        if min(map(min, rem)) >= 0:
            val += weight*direct(tuple(sorted(rem, reverse=True)), columns[1:])
    return val


def test():
    X = tuple(partitions(b, (b,)*a))
    Y = tuple(partitions(a, (b,)*a))
    cols = [{y: direct(x, y) for y in Y} for x in X]
    rk = rank(cols, m)
    print("direct Cauchy matrix at parameter one", len(X), len(Y), "rank", rk)
    assert rk == len(X)


if __name__ == "__main__":
    symbolic()
    test()
