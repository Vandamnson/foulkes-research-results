"""An exact translation minor and the twenty-column example."""
from itertools import combinations, combinations_with_replacement, permutations
from collections import Counter


def rank(rows):
    # Exact rational elimination with integer row operations.
    out = {}
    for row in rows:
        while row:
            i = min(row)
            if i not in out:
                out[i] = row
                break
            ref = out[i]
            tmp = {j: ref[i]*row.get(j, 0)-row[i]*ref.get(j, 0)
                   for j in row.keys() | ref.keys()}
            row = {j: c for j, c in tmp.items() if c}
    return len(out)


def translation():
    # Evaluate the twenty singles at the identity in the monomial basis.
    cubics = list(combinations_with_replacement(range(4), 3))
    pairs = list(combinations(range(len(cubics)), 2))
    quartics = list(combinations_with_replacement(range(4), 4))
    cols = []
    for i, j in pairs:
        for f in quartics:
            derivs = {}
            for h in set(f):
                rem = list(f)
                rem.remove(h)
                if tuple(rem) == cubics[j]:
                    derivs[4*i+h] = f.count(h)
                if tuple(rem) == cubics[i]:
                    derivs[4*j+h] = -f.count(h)
            cols.append(derivs)
    assert len(cols) == 6650 and rank(cols) == 80
    print("pair count and contraction rank", len(cols), 80)


def quintic():
    # Newton recurrence for Sym^n(Sym^5), indexed by sorted weights.
    # Every subtraction uses one full weight orbit of Sym^5.
    from functools import lru_cache
    weights = [tuple(c.count(i) for i in range(4))
               for c in combinations_with_replacement(range(4), 5)]
    @lru_cache(None)
    def coeff(w):
        n = sum(w)//5
        if not n:
            return 1
        total = 0
        for u in weights:
            bound = min(w[i]//v for i, v in enumerate(u) if v)
            for j in range(1, bound+1):
                total += coeff(tuple(sorted(x-j*y for x, y in zip(w, u))))
        assert total % n == 0
        return total//n
    terms = Counter()
    for pi in permutations(range(4)):
        sign = (-1)**sum(pi[i] > pi[j] for i, j in combinations(range(4), 2))
        w = tuple(sorted(10-i+pi[i] for i in range(4)))
        terms[w] += sign
    v = sum(sign*coeff(w) for w, sign in terms.items())
    assert v == 3
    print("quintic degree eight via Newton recurrence", v)


def boundary(x):
    a, m = 268+4*x, 2*x+48
    b, c, h, l = a+1, a+3, 125+x, 149+3*x
    assert a == 220+m+2*x and m%8 == 0 and a-4-l > 0
    assert 211+3*x//2+5*m//4 == c
    assert h == 101+m//2 and l == 101+m+x
    assert h*(c+4)+(l-h)*(c+2)+(a-4-l)*c == a*b
    assert a+(a+12)//2-2*l == 110


def pencil():
    # Jacobi-Trudi and Weyl alternation on the two quintic rows.
    data = [Counter() for i in range(6)]
    data[0][(0,)*4] = 1
    for c in combinations_with_replacement(range(4), 5):
        u = tuple(c.count(i) for i in range(4))
        for i in range(1, 6):
            for v, value in data[i-1].items():
                w = tuple(x+y for x, y in zip(u, v))
                if max(w) <= 13:
                    data[i][w] += value
    def at(i, j, w):
        return sum(value*data[j][tuple(x-y for x, y in zip(w, v))]
                   for v, value in data[i].items())
    val = 0
    for pi in permutations(range(4)):
        sign = (-1)**sum(pi[i] > pi[j] for i, j in combinations(range(4), 2))
        w = tuple(10-i+pi[i] for i in range(4))
        val += sign*(at(4, 4, w)-at(3, 5, w))
    print("quintic pencil width four", val)
    assert val > 0


def trial(x):
    m, a = 20*x+112, 6772+40*x
    b, c, h = a+1, a+3, x+661
    assert m%8 == 0 and a == 6660+20*x+m
    n = a-4-h-m
    assert n > 0 and c%2 == 1
    assert (c+20)*h+(c+3)*m+c*n == a*b
    assert 5+6650-20+15*x+5*m//4 == c
    assert 19*35-4+x == h
    assert 20*h+3*m == 2*a+12
    assert 2*(h+m) < a+(20*h+3*m-a)//2
    return a, b, h, m, n


if __name__ == "__main__":
    translation()
    quintic()
    pencil()
    for x in range(2, 2002, 2):
        trial(x)
        boundary(2*x)
    print("first a b h m and number at c", *trial(2))
    print("family sizes checked per example", 1000)
