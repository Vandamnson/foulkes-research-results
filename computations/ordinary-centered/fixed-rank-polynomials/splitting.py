"""Test the line criterion in finite quotients of monomial algebras through degree 4."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement, product
from random import Random

P = 1000003
rng = Random(23151)


def rank(rows):
    pivots = {}
    for row in rows:
        col = {i: t % P for i, t in enumerate(row) if t % P}
        while col:
            k = min(col)
            if k not in pivots:
                c = pow(col[k], -1, P)
                pivots[k] = {i: x*c % P for i, x in col.items()}
                break
            c = col[k]
            for i, t in pivots[k].items():
                col[i] = (col.get(i, 0)-c*t) % P
                if not col[i]:
                    del col[i]
    return len(pivots)


def divides(a, b):
    return all(a.count(t) <= b.count(t) for t in set(a))


def criterion(old, minimal, g):
    n = old+g
    gens = minimal + [(i,i) for i in range(old,n)]

    @lru_cache(None)
    def allowed(a):
        return not any(divides(z,a) for z in gens)

    spaces = [[z for z in combinations_with_replacement(range(n), d) if allowed(z)]
              for d in range(5)]
    expected = {i for i in range(n) if (i,i) in gens and
                all(i not in z for z in gens if z != (i,i))}
    # L is given by differentiating the ideal. Checking the generators suffices.
    L = {i for i in range(n) if all(i not in z for z in gens)}
    a_star = n - len(L)
    tested = possible = split = 0
    for ell in product(range(2), repeat=n):
        support = [i for i in range(n) if ell[i]]
        if not support:
            continue
        tested += 1
        if any(allowed(z) for z in combinations_with_replacement(support,2)):
            continue
        possible += 1
        A = []
        for gen in gens:
            rows = defaultdict(lambda: [0]*n)
            for j, i in enumerate(gen):
                m = gen[:j] + gen[j+1:]
                for t in support:
                    mono = tuple(sorted(m+(t,)))
                    if allowed(mono):
                        rows[mono][i] += 1
            A.extend(rows.values())
        good = (rank(A) < a_star and rank(A+[ell]) >= a_star)
        mult_rank = 1
        for j in range(2,5):
            rows = defaultdict(lambda: [0]*len(spaces[j-1]))
            for i, z in enumerate(spaces[j-1]):
                for t in support:
                    mono = tuple(sorted(z+(t,)))
                    if allowed(mono):
                        rows[mono][i] += 1
            new_rank = rank(rows.values())
            assert new_rank + mult_rank <= len(spaces[j-1])
            good &= (new_rank + mult_rank == len(spaces[j-1]))
            mult_rank = new_rank
        assert good == (len(support) == 1 and support[0] in expected)
        split += int(good)
    assert split == len(expected)
    return tested, possible, split


print('old rank, ideals, tested lines, square-zero lines, split lines')
for old in range(1,5):
    systems = []
    for _ in range(20):
        gens = []
        for d in [2,3,4]:
            for z in combinations_with_replacement(range(old), d):
                if rng.randrange(d) == 0 and not any(divides(t,z) for t in gens):
                    gens.append(z)
        systems.append(gens)
    systems.extend([[], [(i,i) for i in range(old)],
                    list(combinations_with_replacement(range(old),2))])
    data = []
    for minimal in systems:
        base = criterion(old, minimal, 0)
        data.append(base)
        for g in [1,3,4]:
            obs = criterion(old, minimal, g)
            assert obs[1:] == (base[1]+g, base[2]+g)
            data.append(obs)
    print(old, len(data), *(sum(row) for row in zip(*data)))
