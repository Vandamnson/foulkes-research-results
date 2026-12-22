"""Diagonal projection and fixed point traces by alternating character sums."""
from collections import Counter
from functools import cache
from itertools import product
from math import factorial, prod
from ratios import cells, trans
assert __debug__


def parts(n, cap):
    if n == 0:
        yield ()
    for i in range(min(n, cap), 0, -1):
        for p in parts(n-i, i):
            yield (i,)+p


def class_size(c):
    return factorial(sum(c))//prod(h**v*factorial(v) for h, v in Counter(c).items())


@cache
def char(p, c):
    # Frobenius: subtract one cycle in a chosen shifted coordinate,
    # then straighten before proceeding to the next cycle.
    if not c:
        return int(not sum(p))
    out = 0
    for i in range(len(p)):
        b = [k-j for j, k in enumerate(p)]
        b[i] -= c[0]
        if min(b) <= -len(p) or len(set(b)) != len(b):
            continue
        sign = (-1)**sum(k > b[i] for k in b[i+1:])
        s = tuple(x+j for j, x in enumerate(sorted(b, reverse=True)))
        out += sign*char(tuple(k for k in s if k), c[1:])
    return out


@cache
def dim(p):
    return factorial(sum(p))//prod(h for i, j, h in cells(p))


if __name__ == "__main__":
    for n in range(2, 11):
        ps = list(parts(n, n))
        weights = [(c, class_size(c), (-1)**(n-len(c))) for c in ps]
        total = factorial(n)
        assert sum(t for c, t, s in weights) == total
        tests = pos = 0
        for pi in ps:
            assert char(pi, (1,)*n) == dim(pi)
            for c in ps:
                if len(c) == n:
                    continue
                # An s-cycle can be separated by a star word. Allow all
                # tuples with coincidences or meeting the other cycles.
                s, rest = c[0], sum(j for j in c[1:] if j > 1)
                clean = prod(range(n-rest-s+1, n-rest))
                all_words = (n-1)**(s-1)
                norm = max(pi[0]-1, len(pi)-1)
                assert (abs(char(pi, c))*clean <=
                        dim(pi)*(norm**(s-1)+all_words-clean))
            for nu, twist in product(ps, (0, 1)):
                m = sum(sz*sign**twist*char(pi, c)*char(nu, c)
                        for c, sz, sign in weights)
                assert m == total*int(nu == (trans(pi) if twist else pi))
                assert m*dim(pi) <= total*dim(nu)
                tests += 1
                pos += m > 0
        print("v", n, "diagonal projections", tests, "positive", pos,
              "nonidentity traces", len(ps)*(len(ps)-1))
