"""Small exact checks for Direct.md. Standard library only.

These exercise the exterior restriction, divided-power coefficients,
ordinary-label filters, basis tests, degree budgets and tag decoder.
They do not check the asymptotic chain estimate or prove the theorem.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import factorial, prod
from random import Random


def interior(form, wedge):
    result = Counter()
    for term, mult in wedge.items():
        for pos, i in enumerate(term):
            result[term[:pos] + term[pos+1:]] += mult * form[i] * (-1)**pos
    return {key: m for key, m in result.items() if m}


def exterior():
    examples = 0
    # Anchor chart (1,0), (1,1). Restriction of each remaining
    # coordinate has a diagonal pivot on nonanchors up to sign.
    for b in range(4, 10):
        rows = [(1,) * b, tuple(range(b))]
        phi = {tuple(range(b)): 1}
        for row in rows:
            phi = interior(row, phi)
        coordinates = [tuple(int(i == j) for i in range(b)) for j in range(b)]
        for d in range(b-1):
            for indices in combinations(range(b), d):
                wedge = phi
                for i in indices:
                    wedge = interior(coordinates[i], wedge)
                assert all(not interior(row, wedge) for row in rows)
                assert len(wedge) == (b-d)*(b-d-1)//2
                for term, value in wedge.items():
                    assert set(term).isdisjoint(indices)
                    i, j = sorted(set(range(b)) - set(term) - set(indices))
                    assert abs(value) == j-i
                if not set(indices).intersection({0, 1}):
                    pivot = tuple(i for i in range(2, b) if i not in indices)
                    assert abs(wedge[pivot]) == 1
                examples += 1
    print("Exterior contractions and nonanchor pivots", examples)


def simultaneous(word, donors):
    """Coefficient of independent substitutions on ordered tensor slots."""
    options = [list(combinations([j for j, x in enumerate(word) if x == i], t))
               for i, t, u in donors]
    result = Counter()
    for chosen in product(*options):
        replacements = [(pos, u) for hits, (_, _, u) in zip(chosen, donors)
                        for pos in hits]
        for outputs in product(*[[(pos, j, m) for j, m in enumerate(u) if m]
                                  for pos, u in replacements]):
            new = list(word)
            for pos, j, m in outputs:
                new[pos] = j
            result[tuple(new)] += prod(m for pos, j, m in outputs)
    return {key: m for key, m in result.items() if m}


def ordered(word, groups):
    """Product of the corrected infinitesimal operators, then factorials."""
    vector = {word: 1}
    denominator = 1
    for u, indices in groups:
        denominator *= prod(factorial(m) for m in Counter(indices).values())
        for n, i in enumerate(indices):
            result = Counter()
            for term, coeff in vector.items():
                result[term] -= n * u[i] * coeff
                for j, x in enumerate(term):
                    if x == i:
                        for z, m in enumerate(u):
                            if m:
                                result[term[:j]+(z,)+term[j+1:]] += m * coeff
            vector = {key: m for key, m in result.items() if m}
    assert all(m % denominator == 0 for m in vector.values())
    return {key: m // denominator for key, m in vector.items()}


def coefficient_test():
    trials = 0
    for n, alph, groups in [
            (4, 3, [((1, -3, 2), (0, 1))]),
            (5, 3, [((-1, -1, 2), (0, 1, 0))]),
            (5, 3, [((-1, 0, 2), (0, 0)), ((0, -1, -3), (1,))]),
            (4, 5, [((-1, -1, 0, 0, 2), (0, 1)),
                     ((0, 0, -1, -1, -3), (3, 2))])]:
        donors = [(i, t, u) for u, indices in groups
                  for i, t in Counter(indices).items()]
        for word in product(range(alph), repeat=n):
            expected = simultaneous(word, donors)
            assert ordered(word, groups) == expected
            trials += 1
    print("Simultaneous replacement and corrected product", trials)


def rank(columns, p=1009):
    basis = {}
    for column in columns:
        column = {k: v % p for k, v in column.items() if v % p}
        while column:
            j = min(column)
            c = column[j]
            if j not in basis:
                inv = pow(c, -1, p)
                basis[j] = {k: v * inv % p for k, v in column.items()}
                break
            for k, v in basis[j].items():
                a = (column.get(k, 0) - c*v) % p
                if a:
                    column[k] = a
                else:
                    column.pop(k, None)
    return len(basis)


def rank_test():
    # Two groups of two donors, one shift each. The 400 words have
    # each donor weight R+t=3. Keep the original rows as a rank witness.
    left = sorted(set(permutations((0,)*3 + (1,)*3)))
    right = sorted(set(permutations((2,)*3 + (3,)*3)))
    inputs = [x+y for x, y in product(left, right)]
    rows = {w: i for i, w in enumerate(inputs)}
    donors = [(i, 1, (-1, -1, 0, 0) if i < 2 else (0, 0, -1, -1))
              for i in range(4)]

    def columns():
        for word in inputs:
            yield {rows[v]: n for v, n in simultaneous(word, donors).items()
                   if v in rows}

    r = rank(columns())
    assert r == len(inputs)
    print("Two-anchor ordered tensor minor rank modulo 1009", r)


def donor_pairs(n, m):
    for first in combinations(range(n), m):
        for second in combinations([i for i in range(n) if i not in first], m):
            yield (first, second)


def filters():
    trials = 0
    for n, m, t in [(5, 0, 1), (6, 1, 2), (6, 2, 1), (6, 3, 2)]:
        pairs = list(donor_pairs(n, m))
        for pair in pairs:
            slopes = [0 if i in pair[0] else 1 if i in pair[1] else i+2
                      for i in range(n)]
            live = []
            for candidate in pairs:
                value = prod((slope-id_)**t for id_, group in enumerate(candidate)
                             for i, slope in enumerate(slopes) if i not in group)
                if value:
                    live.append(candidate)
                for i in range(n):
                    transferred = t * sum(i in group for group in candidate)
                    filter_cost = t * sum(i not in group for group in candidate)
                    assert transferred + filter_cost == 2*t
                trials += 1
            assert live == [pair]
    print("Filtered donor pairs and uniform degrees", trials)


def markers():
    count = 0
    for b in range(4, 13):
        for i, j in product(range(b), repeat=2):
            diagonal = prod(j-r for r in range(b) if r != i)
            assert bool(diagonal) == (i == j)
            count += 1
    print("Ordered marker one-factor dual tests", count)


def tags():
    # One exact grid assignment. T is a multiple of 10, so the
    # three batches of lengths T/10, 8T/10, T/10 fit without padding.
    rng = Random(248831)
    T, g = 6000, 7
    a, k = 10**18, 16000*T
    P = (101*T + 99)//100
    count = 0
    for e in (-3*a, -1, 0, 2000*T):
        raw = []
        for low, high in ((max(-g, e), 1000*T), (max(e, 1000*T), 2*k),
                          (2*k, a+1)):
            if low < high:
                for _ in range(500):
                    d = rng.randrange(low, high)
                    b = rng.randint(0, min(d+g, 7*k))
                    raw.append((d, b))
        raw += [(2*k, i%13) for i in range(2*T)]
        hist = defaultdict(list)
        for d, b in raw:
            deficient = d < 1000*T
            divisor = T if deficient else 4*min(d, 2*k)//5
            c, x = divmod(b, divisor)
            if deficient:
                assert c <= 1001
            hist[deficient, x, c].append((d, b))

        # Restore peeled labels in donor index order. Resolve an exception
        # solely from its saved tag, all other tags from position and color.
        donors = []
        needed = T//4
        for tag in sorted((z for z in hist if not z[0] and not z[2]),
                          key=lambda z: (-len(hist[z]), z)):
            used = min(len(hist[tag])-1, needed)
            if used:
                donors.append((tag, used))
                needed -= used
            if not needed:
                break
        assert not needed
        peel_record = {}
        for tag, used in sorted(donors):
            for _ in range(used):
                i = len(peel_record)
                hist[2, i, 0].append(hist[tag].pop())
                peel_record[i] = tag
        exceptional = [(2, 0, 0), (False, 0, 0)]
        if any(z[0] == 1 for z in hist):
            exceptional.append(min(z for z in hist if z[0] == 1))
        exceptional += [z for z in sorted(hist) if z not in exceptional][:3]
        saved = {T+i: z for i, z in enumerate(exceptional)}
        flags = {}
        recovered = []
        for tag, values in sorted(hist.items()):
            status, x, c = tag
            block, index = divmod(x, T)
            base = 2*T if status else 4*T + block*P
            offset = (113*c+101*block+53*status) % T
            if tag in exceptional:
                position = T + exceptional.index(tag)
                decoded = saved[position]
            elif status == 2:
                position = x
                decoded = (2, position, 0)
            else:
                position = base + (index + offset) % T
                flag = position < 4*T
                block2, rank2 = ((0, position-2*T) if flag
                                 else divmod(position-4*T, P))
                offset2 = (113*c+101*block2+53*flag) % T
                decoded = (flag, T*block2 + (rank2-offset2) % T, c)
            assert decoded == tag
            assert flags.setdefault(position, status == 1) == (status == 1)
            if status == 2:
                decoded = peel_record[decoded[1]]
            for d, b in values:
                new_d = d + (0 if tag in exceptional else c)
                if status == 1:
                    new_d += 2000*T
                assert 1000*T <= new_d <= a
                assert position <= 22*min(new_d, 2*k)//25
                r = T if decoded[0] else 4*min(d, 2*k)//5
                recovered.append((d, decoded[1]+decoded[2]*r))
                count += 1
        assert Counter(recovered) == Counter(raw)
    print("Tag decodings with peeled and exceptional labels", count)


def budgets():
    # Multiplicities are aggregated. No array has length a.
    trials = 0
    for T, g, mult, shift in product((5000, 8000), (1, 9),
                                     (-5, -1, 0, 1, 5), (0, 1, 3)):
        k = 15000*T
        a = 10**18
        b = a+g
        e = mult*a if mult < 0 else mult*T
        q = a-e
        H, t, t1 = 2*T, T//100, k//40
        m = (max(0, H-e)+t-1)//t
        R = m*t
        d0 = (a-2-m)*t
        assert 2*m < a-2 and H <= e+R <= a
        rich = max(2*k + shift*k, e)
        lows = [max(1000*T, e), max(1800*T, e), 19*k//10-1]
        degrees = Counter(lows)
        degrees[rich] += a-5
        assert sum(degrees.values()) == a-2
        markers = [e+R, e+R, a//4] + [a]*(g-1)
        residuals = Counter(d-H for d in markers)
        used = n = 0
        for d, count in degrees.items():
            assert d >= 1000*T
            if m:
                assert d-e >= R+t
            cap = 22*min(d, 2*k)//25
            high = 10*d >= 19*k
            n += high*count
            used += count*cap
            residuals[d-2*t-H-cap-t1*high] += count
        assert min(residuals) >= 0 and max(residuals) <= a
        B = a*k+a+1
        u = 2*(B-q)-2*d0-used-b*H-n*t1
        delta = sum(c*d for d, c in degrees.items()) + 2*e + sum(markers[2:])-2*(B-q)
        assert delta >= 0 and 100*u >= 18*a*k
        assert sum(c*d for d, c in residuals.items()) == delta+u
        ell = 3*b+(u-3*b) % 4
        j = (u-ell)//4
        assert sum(c*min(j, d//2) for d, c in residuals.items()) >= 2*j
        assert (used+ell-n*t1) % 2 == 0 and ell <= n*t1//20
        h = g+2
        assert 10*(b*h+2*d0) <= b*(H-h)
        assert (b*h+2*d0 - b*(H-h)) % 2 == 0
        trials += 1
    print("Two-row budgets, parity and residual capacities", trials)


def graph_test():
    count = 0
    for b in range(4, 8):
        for capacities in product(range(1, b+1), repeat=b):
            if list(capacities) != sorted(capacities):
                continue
            for delta in (0, 1, 5, 12):
                u = sum(capacities)-delta
                ell = 3*b+(u-3*b) % 4
                if u < ell:
                    continue
                j = (u-ell)//4
                ends = [i for i, r in enumerate(capacities)
                        for _ in range(min(j, r//2))][:2*j]
                assert len(ends) == 2*j
                assert all(x != y for x, y in zip(ends[:j], ends[j:]))
                rem = [r-2*ends.count(i) for i, r in enumerate(capacities)]
                assert min(rem) >= 0 and sum(rem) == ell+delta
                count += 1
    print("Small residual graphs with exact free degrees", count)


if __name__ == "__main__":
    exterior()
    coefficient_test()
    rank_test()
    filters()
    markers()
    tags()
    budgets()
    graph_test()
