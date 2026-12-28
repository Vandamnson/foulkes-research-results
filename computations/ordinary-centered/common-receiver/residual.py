"""Independent small checks of the bracket spans in Section 7."""
from functools import lru_cache
from itertools import combinations
from math import prod
from random import Random


@lru_cache(None)
def pairings(degrees):
    """Two-row semistandard tableaux with prescribed content."""
    def walk(i, a, b):
        if i == len(degrees):
            if len(a) == len(b):
                yield tuple(zip(a, b))
            return
        for x in range(degrees[i]+1):
            y = degrees[i]-x
            if len(b)+y <= len(a) and len(a)+x <= sum(degrees)//2:
                yield from walk(i+1, a+(i,)*x, b+(i,)*y)
    return list(walk(0, (), ()))


def relations(d):
    for size in (3, 4):
        for subset in combinations(range(len(d)), size):
            tail = tuple(c-2*(i in subset) for i, c in enumerate(d))
            if min(tail) < 0:
                continue
            for other in pairings(tail):
                if size == 3:
                    a, b, c = subset
                    yield other, ((a, b), (b, c), (c, a)), None
                else:
                    a, b, c, e = subset
                    first = ((a, b), (c, e))*2
                    for second in [((a, c), (b, e)), ((a, e), (b, c))]:
                        yield other, first, second*2


def span(degrees):
    p = 10007
    R = Random(9421)
    dim = len(pairings(degrees))
    pts = [[R.randrange(p) for _ in degrees] for _ in range(dim+4)]
    piv = {}
    def evaluate(z, factors):
        return 0 if factors is None else prod(z[i]-z[j] for i, j in factors) % p
    for tail, first, second in relations(degrees):
        v = [evaluate(z, tail)*(evaluate(z, first)-evaluate(z, second)) % p
             for z in pts]
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in piv:
                u = pow(v[i], -1, p)
                piv[i] = [x*u % p for x in v]
                break
            v = [(x-v[i]*y) % p for x, y in zip(v, piv[i])]
        if len(piv) == dim:
            break
    assert len(piv) == dim, (degrees, dim, len(piv))
    return dim


if __name__ == "__main__":
    for c in (3, 4):
        for n in range(2, 7):
            d = (c, c)+(2,)*n
            print("two degrees", c, "quadratic labels", n, "full rank", span(d))
