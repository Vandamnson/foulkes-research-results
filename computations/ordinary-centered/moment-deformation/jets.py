"""Exact small tests of Jets.md using both orbit rows and formal series."""
from collections import Counter
from functools import cache
from itertools import product
from math import comb, factorial

from layers import distinct, lists, reduce_row, shapes, small, weyl


@cache
def curve(wt, a):
    """Coefficient of t^a in a product of independent series of order one."""
    if not any(wt):
        return (((), 1),) if a == 0 else ()
    i = next(i for i, w in enumerate(wt) if w)
    rest = wt[:i] + (wt[i]-1,) + wt[i+1:]
    out = Counter()
    for j in range(1, a-sum(rest)+1):
        for m, c in curve(rest, a-j):
            out[tuple(sorted(((i, j),) + m))] += c
    return tuple(out.items())


@cache
def image(word, a):
    # All slots in word have size at least two, so frequency a is
    # never needed for an individual letter. Drop the common factor a^k.
    if not word:
        return (((), 1),)
    out = Counter()
    for m, u in image(word[:-1], a):
        for n, v in curve(word[-1], a):
            out[tuple(sorted(m+n))] += u*v
    return tuple(out.items())


def insert(row, pivots):
    j, w = reduce_row(row, pivots)
    if w:
        pivots[j] = w
    return bool(w)


@cache
def calc(a, k, wt):
    """Two ranks before the cap and the corresponding weight-space basis."""
    words = list(lists(wt))
    low = [w for w in words if len(w) == k and small(w, a)
           and all(sum(q) > 1 for q in w)]
    jet = {}
    for w in low:
        insert(dict(image(w, a)), jet)
    return words, low, len(jet)


@cache
def relations(a, k, wt, cap):
    # Quotient out all terms of order above k at the start. This keeps
    # cancellations at every lower order. All input rows have length > a.
    words, low, jet = calc(a, k, wt)
    pivots = {}
    for w in words:
        if len(w) > a and small(w, cap):
            row = {m: x for m, x in distinct(w, cap).items() if len(m) <= k}
            insert(row, pivots)
    more = dict(pivots)
    rank = sum(insert({m: 1}, more) for m in low)
    return rank, pivots


def sorted_weight(w):
    return tuple(sorted((x for x in w if x), reverse=True))


@cache
def weight(a, k, wt):
    # Taking cap d is the same as leaving the cap off in degree d.
    rank, _ = relations(a, k, wt, sum(wt))
    jet = calc(a, k, wt)[2]
    assert jet <= rank
    return rank, jet


def multiplicities(a, k, rho):
    output = [0, 0]
    for e, w in weyl(rho):
        if min(w) >= 0:
            val = weight(a, k, sorted_weight(w))
            for j in range(2):
                output[j] += e*val[j]
    return tuple(output)


@cache
def coefficient(k, s, w):
    # Direct product expansion of (2), with one separate dummy variable
    # for the q degree, independent of the orbit rank calculation.
    if any(x < 0 for x in w):
        return 0
    goal = (s,) + w
    tab = Counter({(0,)*len(goal): 1})
    for j in range(1, k+1):
        for color in range(1 if j == k else len(goal)):
            shift = (j,) + tuple(int(color == i+1) for i in range(len(w)))
            for v in list(product(*(range(n+1) for n in goal))):
                rest = tuple(x-y for x, y in zip(v, shift))
                if min(rest) >= 0:
                    tab[v] += tab[rest]
    return tab[goal]


def inclusion(a, k, wt, b):
    """Membership of every projected target row, on an entire weight."""
    words, low, _ = calc(a, k, wt)
    rank, pivots = relations(a, k, wt, b)
    rows = {}
    failed = 0
    for w in words:
        if len(w) > b and small(w, a):
            v = {m: x for m, x in distinct(w, a).items() if len(m) == k}
            if insert(v, rows) and reduce_row(v, pivots)[1]:
                failed += 1
    return failed, len(rows), rank, len(low)-len(rows)


def clear():
    for f in (calc, relations, image, weight, distinct):
        f.cache_clear()


def test_characters():
    print('a k s rows  types positive largest-multiplicity')
    for a, k, s, h in [(3, 3, 1, 3), (4, 2, 1, 3), (4, 2, 2, 3),
                        (5, 2, 2, 3), (6, 2, 2, 2), (4, 3, 1, 2),
                        (4, 3, 2, 2), (5, 3, 3, 2)]:
        d = k*a-s
        values = []
        for rho in shapes(d, h, d):
            if 2*s >= a and sum(rho[1:]) > a-s:
                continue
            expected = sum(e*coefficient(k, s, w) for e, w in weyl(rho[1:]))
            actual, detected = multiplicities(a, k, rho)
            assert actual == detected == expected, (a, k, s, rho, actual, detected, expected)
            values.append(expected)
        print(a, k, s, h, ' ', len(values), sum(x > 0 for x in values), max(values))
        clear()


def test_caps():
    print('a k s weight  b-range independent-target-rows source-weight-dimensions')
    for a, k, s, marks in [(3, 3, 1, (1, 1)), (3, 4, 1, (2,)),
                            (4, 2, 1, (2, 1)), (4, 3, 2, (1, 1)),
                            (4, 3, 2, (2,)), (5, 2, 2, (3,)),
                            (5, 3, 3, (2,)), (4, 3, 3, (1,))]:
        d = k*a-s
        w = (d-sum(marks),) + marks
        assert sum(marks) <= a-s
        n = 0
        ranks = []
        for b in range(a+1, d):
            bad, nrows, rank, target = inclusion(a, k, w, b)
            assert not bad and target >= rank, (a, b, w)
            n += nrows
            ranks.append(rank)
        print(a, k, s, w, str(a+1)+'..'+str(d-1), n, ranks)
        clear()
    for a, k in [(3, 3), (3, 4), (4, 3), (5, 3)]:
        b = (k-1)*a-1
        bad, nrows, rank, target = inclusion(a, k, (b, 2), b)
        assert bad and target >= rank
        print('outside range, failed inclusion', a, b, (b, 2), 'order', k)
        clear()



@cache
def project(word, a, k):
    """Order k of an orbit row by selecting the block of its first argument."""
    if not k:
        return {(): 1} if not word else {}
    d = sum(map(sum, word))
    if not word or not 2*k <= d <= a*k:
        return {}
    v = word[0]
    counts = Counter(word[1:])
    letters = list(counts)
    out = Counter()
    for sel in product(*(range(n+1) for n in counts.values())):
        x = tuple(v[i]+sum(l[i]*u for l, u in zip(letters, sel)) for i in range(2))
        if not max(2, d-a*(k-1)) <= sum(x) <= min(a, d-2*(k-1)):
            continue
        c = (-1)**sum(sel)*factorial(sum(sel))
        rest = ()
        for l, u in zip(letters, sel):
            c *= comb(counts[l], u)
            rest += (l,)*(counts[l]-u)
        for w, z in project(rest, a, k-1).items():
            out[tuple(sorted((x,)+w))] += z*c
    return {w: c for w, c in out.items() if c}


def wide(a, k, s, b, p):
    """Independent upper and lower bounds at marked weights 1 and 2."""
    d = k*a-s
    assert (k-1)*a <= b < d and p in (1, 2) and p <= a-s
    space = []
    for delta in product(range(s+1), repeat=k):
        if sum(delta) != s:
            continue
        for y in product(range(p+1), repeat=k):
            if sum(y) != p:
                continue
            word = tuple((a-h-z, z) for h, z in zip(delta, y))
            if tuple(sorted(word)) == word:
                space.append(word)

    # The curve gives a lower bound before capping. All nonlinear lists
    # with length > b have total excess less than d-b.
    mat = {}
    for v in space:
        insert(dict(image(v, a)), mat)
    target = {}
    count = 0
    for cost in range(d-b):
        for mult in range(cost+1):
            for y in range(min(p, cost+mult)+1):
                x = cost+mult-y
                if x > d-p:
                    continue
                for w in lists((x, y)):
                    if len(w) != mult or any(sum(q) < 2 for q in w):
                        continue
                    args = tuple(sorted(w+((1, 0),)*(d-p-x)+((0, 1),)*(p-y)))
                    count += 1
                    row = project(args, a, k)
                    assert all(m in space for m in row)
                    insert(row, target)

    # For the upper bound use just the pair rows j=2, multiplied by
    # pure x powers. They must span the full kernel in these weights.
    pairs = {}
    if p == 2:
        for extra in product(range(s+1), repeat=k-2):
            if sum(extra) > s or tuple(sorted(extra)) != extra:
                continue
            T = 2*a-s+sum(extra)
            assert T >= a+2
            fixed = tuple((a-e, 0) for e in extra)
            row = Counter()
            for r in range(T-a, a+1):
                for j in range(3):
                    term = ((r-j, j), (T-r-2+j, 2-j))
                    row[tuple(sorted(fixed+term))] += (-1)**j*comb(2, j)
            insert({m: c for m, c in row.items() if c}, pairs)
    assert len(pairs)+len(mat) == len(space)
    # The sole source cap generator contributing at this order is pure
    # degree d. The all-linear list represents its polarization.
    cap = project(((0, 1),)*p+((1, 0),)*(d-p), a, k)
    assert insert(cap, pairs)
    assert all(not reduce_row(v, pairs)[1] for v in target.values())
    source_rank = len(space)-len(pairs)
    target_rank = len(space)-len(target)
    print('marks', p, 'slots', len(space), 'curve rank', len(mat),
          'lists', count, 'capped weights', source_rank, target_rank)
    return source_rank, target_rank


def test_wide():
    for a, k in [(9, 4), (9, 5)]:
        s = 4
        d = k*a-s
        b = (k-1)*a
        print('a b tail order', a, b, (d-2, 2), k)
        low = wide(a, k, s, b, 1)
        high = wide(a, k, s, b, 2)
        result = tuple(y-x for x, y in zip(low, high))
        assert result[0] == coefficient(k, s, (2,)) == 5
        assert result[1] >= result[0]
        print('Schur multiplicities at this order', *result)
        clear()
        project.cache_clear()


if __name__ == '__main__':
    test_characters()
    test_caps()
    test_wide()
