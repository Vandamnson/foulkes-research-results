"""Direct Lie cochain ranks versus the two predicted end representations."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations
P = 1009
assert all(P % i for i in range(2, 32))


def rank(columns):
    reduced = {}
    for g in columns:
        f = dict(g)
        while f:
            lead = max(f)
            if lead not in reduced:
                inv = pow(f[lead], -1, P)
                reduced[lead] = {j: t*inv % P for j, t in f.items()}
                break
            a = f[lead]
            for j, t in reduced[lead].items():
                v = (f.get(j, 0)-a*t) % P
                if v:
                    f[j] = v
                else:
                    f.pop(j, None)
    return len(reduced)

assert __debug__


def sign(seq):
    return (-1)**sum(x > y for j, x in enumerate(seq) for y in seq[j+1:])


def normalize(seq, alt):
    if alt and len(set(seq)) != len(seq):
        return (), 0
    return tuple(sorted(seq)), sign(seq) if alt else 1


def monomials(q, s, n):
    enum = combinations if (q+s) % 2 else combinations_with_replacement
    return enum(combinations(range(q), s), n)


@cache
def decomposition(q, s, n):
    weights = Counter(tuple(sum(i in cell for cell in cells) for i in range(q))
                      for cells in monomials(q, s, n))
    perms = [(u, sign(u)) for u in permutations(range(q))]
    out = {}
    for shape in weights:
        if tuple(sorted(shape, reverse=True)) != shape:
            continue
        mul = sum(sgn*weights[tuple(h+u[i]-i for i, h in enumerate(shape))]
                  for u, sgn in perms)
        assert mul >= 0
        if mul:
            out[shape] = mul
    return out


def dim(shape):
    p, q = 1, 1
    for i, j in combinations(range(len(shape)), 2):
        p *= shape[i]-shape[j]+j-i
        q *= j-i
    assert p % q == 0
    return p//q


def check(q, s, n, b):
    c = q-b
    alt = (q+s) % 2
    L = tuple(range(c, q))
    letters = [(i, l) for i in range(c) for l in L]

    def cochains(degree):
        # Work in multidegree (1,...,1) on L. For b=2 take the -1 eigenspace.
        for slots in monomials(q, s, n):
            count = {l: sum(l in cell for cell in slots) for l in L}
            if sum(count.values())+degree != b or max(count.values()) > 1:
                continue
            for wedge in combinations(letters, degree):
                if any(count[l]+sum(t == l for i, t in wedge) != 1 for l in L):
                    continue
                v = slots, wedge
                if b == 1:
                    yield {v: 1}
                    continue

                def swap(i):
                    return 2*c+1-i if i >= c else i

                sg = 1
                raw = []
                for cell in slots:
                    cell, h = normalize(tuple(map(swap, cell)), True)
                    raw.append(cell)
                    sg *= h
                other, h = normalize(raw, alt)
                w, k = normalize([(i, swap(t)) for i, t in wedge], True)
                sg *= h*k
                u = other, w
                if u > v:
                    yield {v: 1, u: -sg}
                elif u == v and sg == -1:
                    yield {v: 1}

    def diff(column):
        out = defaultdict(int)
        for (slots, wedge), coef in column.items():
            for i, l in letters:
                if (i, l) in wedge:
                    continue
                w, sg = normalize(((i, l),)+wedge, True)
                for j, cell in enumerate(slots):
                    if l not in cell or i in cell:
                        continue
                    marked, mult = normalize(tuple(i if v == l else v for v in cell), True)
                    raw, k = normalize(slots[:j]+(marked,)+slots[j+1:], alt)
                    if k:
                        out[raw, w] += sg*mult*k*coef
        return {k: a % P for k, a in out.items() if a % P}

    dimensions, ranks = [], [0]
    for degree in range(b+1):
        images = [diff(v) for v in cochains(degree)]
        assert all(not diff(w) for w in images)
        dimensions.append(len(images))
        ranks.append(rank(images))
    result = [m-ranks[i]-ranks[i+1] for i, m in enumerate(dimensions)]
    predicted = [0]*(b+1)
    for xi, mul in decomposition(q, s, n).items():
        if xi[c:] == (1,)*b:
            predicted[0] += mul*dim(xi[:c])
        if not xi[c-1]:
            predicted[b] += mul*dim(xi[:c-1]+(-b,))
    assert result == predicted, (q, s, n, b, result, predicted)
    print(q, s, n, b, dimensions, result)


print("q s sites isolated cochains cohomology")
for q, s, nmax in [(4, 2, 4), (5, 2, 4), (6, 2, 4), (6, 3, 3), (7, 3, 3)]:
    for n in range(nmax+1):
        for b in [1, 2]:
            check(q, s, n, b)
