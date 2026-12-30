"""Full-rank tests on the specialization used in Section 4."""
from functools import cache
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from math import prod
from random import Random
from adjoints import parity, partitions

P = 1009
assert __debug__ and all(P % i for i in range(2,32))


@cache
def powers(total, length):
    if length == 1:
        return ((total,),)
    return tuple((r,)+v for r in range(total+1) for v in powers(total-r, length-1))


@cache
def weights(j, h, s, alt):
    choices = combinations if alt else combinations_with_replacement
    alphabet = [v for d in range(h, s) for v in powers(d, j)]
    return Counter(tuple(map(sum, zip(*items))) for items in choices(alphabet, j))


def count(j, h, s, gam, alt):
    target = gam+(0,)*(j-len(gam))
    W = weights(j, h, s, alt)
    return sum(parity(p)*W[tuple(x+p[i]-i for i, x in enumerate(target))]
               for p in permutations(range(j)))


def columns(gam, j, c):
    heights = [sum(x >= i for x in gam) for i in range(1, (gam or (0,))[0]+1)]
    def rec(t, col_list, degrees):
        if t == len(heights):
            yield tuple(col_list), tuple(degrees)
            return
        for S in combinations(range(j), heights[t]):
            if t and heights[t] == heights[t-1] and S < col_list[-1]:
                continue
            if all(degrees[i] < c for i in S):
                new = [x+int(i in S) for i, x in enumerate(degrees)]
                yield from rec(t+1, col_list+[S], new)
    yield from rec(0, [], [0]*j)


def orbits(j, h, s, gam, alt):
    seen = set()
    for parts, deg in columns(gam, j, s):
        if min(deg) < h or max(deg) > s or parts in seen:
            continue
        terms = Counter()
        for order in permutations(range(j)):
            image = [tuple(order[i] for i in c) for c in parts]
            sign = parity(order)**alt*prod(map(parity, image))
            key = tuple(sorted((tuple(sorted(c)) for c in image), key=lambda c: (-len(c), c)))
            seen.add(key)
            terms[key] += sign
        if any(terms.values()):
            yield [(k, tuple(s+1-sum(i in c for c in k) for i in range(j)), a)
                   for k, a in terms.items() if a]


def rank(rows):
    piv = {}
    for row in rows:
        for i, x in enumerate(row):
            if x:
                if i not in piv:
                    piv[i] = [v*pow(x, -1, P) % P for v in row]
                    break
                row[:] = [(a-x*b) % P for a, b in zip(row, piv[i])]
    return len(piv)


def value(j, ell, gam, polys, q, rng):
    t = [0]
    while 0 in t:
        other = [rng.randrange(1, P) for _ in range(j-1)]
        t = other+[(-1-sum(other)) % P]
    rows = [[1, 0]+t, [0, 1]+t]
    for _ in gam:
        rows.append([0, 0]+[rng.randrange(P) for _ in t])

    @cache
    def det(c):
        if not c:
            return 1
        return sum((-1)**(len(c)-1+i)*rows[len(c)-1][v]*det(c[:i]+c[i+1:])
                   for i,v in enumerate(c)) % P

    ans = [0]*len(polys)
    for new in permutations(range(j+2), 2):
        old = tuple(i for i in range(j+2) if i not in new)
        power = ell-(gam or (0,))[0]
        assert power > 0
        if not det(new):
            continue
        factor = parity(new+old)**q*pow(det(new), power, P)

        @cache
        def det_old(c):
            return det(new+tuple(old[i] for i in c))

        @cache
        def prefactor(r):
            if j == 1:
                pairs = [(0,)]
            else:
                top = sum(sorted(r)[-2:])
                pairs = [(u, v) for u, v in combinations(range(j), 2) if r[u]+r[v] == top]
            return sum(prod(pow(det((i,new[1])), r[p]-int(p in pair), P)
                            * pow(det((new[0],i)), int(p in pair), P)
                            for p,i in enumerate(old)) for pair in pairs) % P

        for i,f in enumerate(polys):
            u = sum(w*prod(map(det_old, c))*prefactor(r) for c,r,w in f)
            ans[i] = (ans[i]+factor*u) % P
    return ans


def compare(j,h,s):
    rng = Random(121719+j*100+h*10+s)
    nlabels = total = maximum = empty = 0
    for degree in range(j*h, j*(s-1)+1):
        R = j*s-degree
        if R < j+2 or R < s or (j == 1 and degree):
            continue
        ell = s+1
        q = ell+R
        for gam in partitions(degree, j, s):
            expected = count(j, h, s, gam, q % 2)
            assert expected >= 0
            if not expected:
                continue
            polys = list(orbits(j, h, s-1, gam, q % 2))
            got = rank(value(j, ell, gam, polys, q, rng) for _ in range(expected+4))
            assert got == expected, (j,h,s,gam,got,expected)
            nlabels += 1
            total += got
            empty += int(not gam)
            maximum = max(maximum,got)
    print(j,h,s,nlabels,total,maximum,empty,flush=True)


if __name__ == "__main__":
    print("j h s positive rank-sum max-rank empty-label")
    for j in range(3, 10):
        compare(1,0,j)
    for args in ((2,0,6),(2,1,7),(3,0,5),(3,1,6),(4,0,4),(4,1,4),(5,0,3)):
        compare(*args)
