"""Exact finite checks for moment-curve interpolation, balancing and GT chains."""

from collections import Counter
from itertools import combinations, permutations, product, accumulate
from math import factorial, prod
from random import Random

PRIME = 2147483647


def orbit_test():
    def minor(columns):
        return prod(z[j] - z[i] for i, j in combinations(columns, 2)) % PRIME

    def ratio(a, b, c, d):
        num, den = (z[b]-z[a])*(z[d]-z[c]), (z[c]-z[a])*(z[d]-z[b])
        return num * pow(den, -1, PRIME) % PRIME

    for n in range(5, 9):
        z = Random(n).sample(range(1, PRIME), n)
        values = {idx: ratio(*idx) for idx in permutations(range(n), 4)}
        assert len(set(values.values())) <= n**4
        count = 0
        for p in range(2, n-1):
            tuples = set()
            den_count = Counter()
            for col in range(3, n):
                common = tuple(i for i in range(3, n) if i != col)[:p-2]
                for pair in ((0, 2), (1, col)):
                    for shift in range(n):
                        for pos in common + pair:
                            den_count[(pos + shift) % n] += n**4-1
            D = 2*n*(n-3)*(n**4-1)
            assert len(den_count) == n and all(n*w == D*p for w in den_count.values())
            minors = {indices: minor(indices) for indices in permutations(range(n), p)}
            for perm in permutations(range(n)):
                a, b, c = perm[:3]
                row = []
                for d in perm[3:]:
                    common = tuple(i for i in perm[3:] if i != d)[:p-2]
                    num = minors[common+(a,b)] * minors[common+(c,d)]
                    den = minors[common+(a,c)] * minors[common+(b,d)]
                    assert den and (num - values[a,b,c,d]*den) % PRIME == 0
                    row.append(values[a,b,c,d])
                tuples.add(tuple(row))
                count += 1
            assert len(tuples) == factorial(n)
        print('orbit rank', n, 'heights', n-3, 'evaluations', count,
              'distinct ratios', len(set(values.values())))


def balanced(weights, h, v, old, p):
    H, J = h//2, h - h//2
    lo, high_count = divmod(sum(weights) - H*p, J)
    ys = [p]*H + [lo]*(J-high_count) + [lo+1]*high_count
    assert sum(weights) == sum(ys)
    assert min(ys)*10*h >= v and max(ys)*10*h <= (10*h-1)*v
    hits = {x: old[x] for x in set(ys)}
    return ys, hits


def partial_sums(values):
    return list(accumulate(sorted(values, reverse=True)))


def ceil_div(num, den):
    return -((-num)//den)


def balancing_test():
    rng = Random(1121)
    tests = choices = largest = 0
    for h in (21, 22, 25, 40, 41, 60, 65, 80):
        m = ceil_div(20*h, 21)
        assert m < h
        for case in range(3):
            v = 35*h*h + rng.randrange(h)
            weights = [v] + [rng.randrange(h+1) for _ in range(m)]
            weights += [rng.randrange(h+1, v) for _ in range(h-m-1)]
            total = sum(weights)
            low = ceil_div(5*total-4*v, 5*h)
            high = (5*total+4*v)//(5*h)
            # Use a dense interval, an interval skewed by repeated degrees,
            # and a few degrees with very high multiplicities.
            old = Counter()
            budget = 21*v//20
            if case == 0:
                old.update({i: budget//(high-low+1) for i in range(low, high+1)})
            elif case == 1:
                old.update(rng.choices(range(low-5, high+6), k=budget))
            else:
                for _ in range(20):
                    old[rng.randint(low, high)] += budget//20
            assert sum(old.values()) <= budget
            incidence = Counter()
            best, keep = None, ()
            for p in range(low, high+1):
                ys, hits = balanced(weights, h, v, old, p)
                incidence.update(hits.keys())
                count = sum(hits.values())
                if best is None or count < best:
                    best, keep = count, (ys, list(Counter(hits).elements()))
                choices += 1
            assert max(incidence.values()) <= 4 and 20*best <= 53*h
            ys, collisions = keep
            n = h + len(collisions)
            largest = max(largest, n)
            assert n <= 4*m
            before = partial_sums(weights + collisions)
            after = partial_sums(ys + collisions)
            assert min(a-b for a,b in zip(before[:-1], after[:-1])) * n**3 >= v
            tests += 1
    print('balancing cases', tests, 'degree choices', choices, 'largest rank', largest)


def valid(pattern):
    for i, row in enumerate(pattern):
        if len(row) != i or (i and row[-1] < 0):
            return False
        if i and any(not (a >= c >= b)
                     for a, b, c in zip(row, row[1:], pattern[i-1])):
            return False
    return True


def weight(pattern):
    return tuple(sum(a)-sum(b) for a, b in zip(pattern[1:], pattern))


def sample_pattern(top, r, s, rng):
    rows = [tuple(top)]
    while len(rows[-1]) > r:
        row = rows[-1]
        assert row[-1] == 0
        change = Counter(rng.choices(range(len(row)-1), k=s))
        nxt = tuple(max(row[i+1], x-change[i]) for i, x in enumerate(row[:-1]))
        rows.append(nxt)
    while rows[-1]:
        row = rows[-1]
        rows.append(tuple(rng.randint(b, a) for a, b in zip(row, row[1:])))
    pattern = tuple(reversed(rows))
    assert valid(pattern) and max(weight(pattern)[r:]) <= s
    return pattern


def transform(pattern, r, p, s, c, correction, L, interior):
    n = len(pattern)-1
    m = n-r
    D = m//2*L
    H = D + correction
    shifted_counts = [sum(x > c+H for x in row) for row in pattern[:r+1]]
    shifted = [i for i in range(r) if shifted_counts[i+1] > shifted_counts[i]]
    assert len(shifted) == p
    added = shifted[:p-2]
    rows = []
    for i, row in enumerate(pattern[:r+1]):
        size = sum(j < i for j in added)
        rows.append(tuple(x-H*(x > c+H)+D*(j < size) for j,x in enumerate(row)))
    extra = [(0,L)]
    for x in interior:
        extra.append((x,L-x))
    extra += [(L,0)] + [(0,0)]*(m % 2)
    assert len(extra) == m
    a = b = 0
    upper = []
    for i in range(n,r-1,-1):
        row = tuple(x - correction*(j < p) - a*(j == p-2) - b*(j == p-1)
                    for j,x in enumerate(pattern[i]))
        upper.append(row)
        if i > r:
            u, z = extra[n-i]
            a += u
            b += z
    assert a == b == D and upper[-1] == rows[-1]
    rows += list(reversed(upper[:-1]))
    assert valid(rows)
    expected = list(weight(pattern))
    for pos in shifted:
        expected[pos] -= H
    for pos in added:
        expected[pos] += D
    for j in range(2*(m//2)):
        expected[n-j-1] += L
    assert tuple(expected) == weight(rows)
    for i in range(n,r,-1):
        for j in (p-2,p-1):
            change = rows[i][j] - rows[i-1][j]
            assert change % (s+1) == pattern[i][j]-pattern[i-1][j]
    return tuple(shifted), tuple(rows)


def chains_test():
    rng = Random(820)
    cases = initial = retained = outputs = 0
    for r, m, s, use_corr in product((2,4,6), (4,5,6,7,8,9), (1,3), (False,True)):
        n = r+m
        for p in range(2,r+1):
            corr = 2*n*(n-3)*(n**4-1) if use_corr else 0
            L = 2*(s+1)
            H = corr + m//2*L
            gap = m*s+1 + 2*r*r*H
            top = [gap*(p-i)+r for i in range(p)]
            if s == 3:
                top[:p] = [top[p-1]]*p
            top += [r-i for i in range(p,r)] + [0]*m
            patterns = sorted({sample_pattern(top, r, s, rng) for _ in range(15)})
            hits = Counter()
            for pattern in patterns:
                covered = set()
                for row in pattern[:r+1]:
                    for x in row:
                        block = (x-top[p]-1)//H
                        if 0 <= block < 2*r*r:
                            covered.add(block)
                hits.update(covered)
            assert sum(hits.values()) <= len(patterns)*r*(r+1)//2
            # Select a permissible block with many hits to test the restriction.
            best = max((x for x in range(2*r*r) if 2*hits[x] <= len(patterns)),
                       key=lambda x: hits[x])
            c = top[p]+best*H
            good = [pat for pat in patterns if all(
                not c < x <= c+H for row in pat[:r+1] for x in row)]
            assert 2*len(good) >= len(patterns)
            seen = set()
            length = 2*(m//2)-2
            interior = []
            for xs in product(range(0, L+1, s+1), repeat=length):
                walk = list(accumulate(L-2*x for x in xs))
                if walk[-1] == 0 and min(walk) >= 0:
                    interior.append(xs)
            assert len(interior)*length*(2*length+1) >= 3**length
            for pat in good:
                for xi in interior:
                    result = transform(pat, r, p, s, c, corr, L, xi)
                    assert result not in seen
                    seen.add(result)
            initial += len(patterns)
            retained += len(good)
            outputs += len(seen)
            cases += 1
    print('chain families', cases, 'patterns', initial, 'avoid common block',
          retained, 'distinct outputs with subset', outputs)


if __name__ == '__main__':
    orbit_test()
    balancing_test()
    chains_test()
