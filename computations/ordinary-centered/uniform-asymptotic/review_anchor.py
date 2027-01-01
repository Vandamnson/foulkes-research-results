"""Test §8 on semistandard exterior-column products at simultaneous donor choices.

Choose leading anchors equal to the standard basis and zero the columns in I
inside rho only. The restricted nonanchor covectors form a basis. The maps are
evaluated by integer minors on varied generic flags, modulo a prime, giving a
lower bound on rank in characteristic zero. No sampling is used to estimate
the dimension of the input, which is counted by the tableau basis.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod
from random import Random

P = 1000000007
rng = Random(117)


def choices(rows, alphabet, least):
    cols = tuple(sum(x > j for x in rows) for j in range(max(rows)))
    allcols = {h: tuple(combinations(range(alphabet), h)) for h in set(cols)}

    def visit(i, word):
        if i == len(cols):
            hist = Counter(j for col in word for j in col)
            if all(hist[j] >= v for j,v in enumerate(least)):
                yield word
            return
        for col in allcols[cols[i]]:
            if i and any(x > y for x,y in zip(word[-1],col)):
                continue
            yield from visit(i+1,word+(col,))
    return list(visit(0,()))


def det(rows):
    if len(rows) == 1:
        return rows[0][0] % P
    return sum((-1)**i * r[0] * det(tuple(v[1:] for v in rows[:i]+rows[i+1:]))
               for i,r in enumerate(rows)) % P


def evaluate(tab, matrix):
    return prod(det(tuple(matrix[i][:len(col)] for i in col)) for col in tab) % P


def all_assignments(regular, d, n):
    if not d:
        yield ()
        return
    for head in combinations(regular,n):
        for tail in all_assignments(tuple(i for i in regular if i not in head),d-1,n):
            yield (head,)+tail


def sample(tabs, alphabet, regular, x, y, c, h):
    # x has only regular columns. Every other column is deficient here.
    mat = [[rng.randrange(P) for j in range(alphabet)] for i in range(alphabet)]
    d = len(x)
    u = [[-sum(v * mat[i][k] for i,v in enumerate(row)) % P
          for k in range(alphabet)] for row in x]
    vals = [0]*len(tabs)
    for sets in all_assignments(tuple(range(regular)),d,h//c):
        scale = 1
        donor = {}
        for j, group in enumerate(sets):
            for i in range(regular):
                if i in group:
                    donor[i] = j
                else:
                    scale = scale * pow(sum(x[l][i]*y[j][l] for l in range(d)),c,P) % P
        if scale == 0:
            continue
        keys = tuple(sorted(donor))

        @lru_cache(None)
        def expand_col(col):
            ix = tuple(i for i in col if i in donor)
            poly = {}
            for m in range(len(ix)+1):
                for chosen in combinations(ix,m):
                    power = tuple(int(i in chosen) for i in keys)
                    v = det(tuple((u[donor[i]] if i in chosen else mat[i])[:len(col)]
                                  for i in col))
                    if v:
                        poly[power] = v
            return poly


        @lru_cache(None)
        def coeff(tab, need):
            if not tab:
                return int(not any(need))
            if max(need) > len(tab) or min(need) < 0:
                return 0
            return sum(value * coeff(tab[:-1],tuple(a-b for a,b in zip(need,power)))
                       for power,value in expand_col(tab[-1]).items()) % P
        for i,tab in enumerate(tabs):
            vals[i] += scale * coeff(tab,(c,)*len(keys))
    return [v%P for v in vals]


def test(alphabet, regular, d, c, h, beta):
    tabs = choices(beta,alphabet,[h+c]*regular)
    assert tabs
    print("alphabet,regular,d,c,H,beta:",alphabet,regular,d,c,h,beta,len(tabs),flush=True)
    x = [[rng.randrange(P) for _ in range(regular)] for _ in range(d)]
    y = [[rng.randrange(P) for _ in range(d)] for _ in range(d)]
    vectors = {}
    for step in range(len(tabs)+2):
        row = sample(tabs,alphabet,regular,x,y,c,h)
        for k,v in vectors.items():
            if row[k]:
                row = [(u-row[k]*t)%P for u,t in zip(row,v)]
        if any(row):
            first = next(i for i,z in enumerate(row) if z)
            inv = pow(row[first],-1,P)
            vectors[first] = [u*inv%P for u in row]
        if len(vectors) == len(tabs):
            break
    assert len(vectors) == len(tabs)
    print("Full rank",len(tabs),"simultaneous choices",len(list(
        all_assignments(tuple(range(regular)),d,h//c))),flush=True)


if __name__ == "__main__":
    for case in [
        (4,3,2,1,1,(4,3,2)), (4,3,2,2,2,(6,5,4)),
        (5,4,2,1,2,(4,4,4,2)), (5,4,3,1,1,(4,3,2,1)),
        (5,3,2,2,2,(6,5,3)), (5,4,2,2,4,(7,7,6,5))
    ]:
        test(*case)
