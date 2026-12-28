"""Occupancy ranks by raising operators in the ordinary monomial basis."""
from collections import Counter
from functools import cache
from character import K, occupied, hw


@cache
def monomials(n, wt):
    if sum(wt) < n:
        return ()
    if len(wt) == 1:
        return ((n,),)
    return tuple((x,)+rest for x in range(min(wt[0], n)+1)
                 for rest in monomials(n-x, wt[1:]))


def partitions(n, c, wt, smallest=()):
    if n == 1:
        if wt >= smallest:
            yield (wt,)
        return
    for u in monomials(c, wt):
        if u < smallest or u[0]*n > wt[0]:
            continue
        residual = tuple(x-y for x, y in zip(wt, u))
        for rest in partitions(n-1, c, residual, u):
            yield (u,)+rest


def raising(f):
    col = Counter()
    for v, k in Counter(f).items():
        for j in range(1, len(v)):
            if not v[j]:
                continue
            w = list(v)
            w[j] -= 1
            w[j-1] += 1
            g = list(f)
            g[g.index(v)] = tuple(w)
            col[j, tuple(sorted(g))] += k*v[j]
    return col


def kernel_sizes(n, c, wt, prime):
    # Start with the monomials killed by projection, then append the others.
    base = {}
    def put(col):
        while col:
            i = max(col)
            if i not in base:
                inv = pow(col[i], -1, prime)
                base[i] = {k: (t*inv) % prime for k, t in col.items()}
                return
            coeff = col[i]
            for k, t in base[i].items():
                r = (col.get(k, 0)-t*coeff) % prime
                if r:
                    col[k] = r
                else:
                    col.pop(k, None)

    terms = sorted(partitions(n, c, wt))
    rest = []
    for f in terms:
        if all(sum(a[2:]) > 0 for a in f):
            rest.append(f)
        else:
            put(raising(f))
    on_kernel = len(terms)-len(rest)-len(base)
    for f in rest:
        put(raising(f))
    full = len(terms)-len(base)
    return len(terms), full, full-on_kernel


def tests():
    jobs = [
        (5, 5, (3, 2, 1), (5,)),
        (6, 4, (3, 2, 1), (4, 5)),
        (7, 4, (3, 2, 2), (6,)),
        (6, 4, (3, 1, 1), (5,)),
        (5, 4, (3, 2), (4, 5)),
        (6, 5, (3, 2), (4, 5)),
    ]
    for n, c, nu, second in jobs:
        for B in second:
            shape = (n*c-sum(nu)-B, B)+nu
            d = shape[0]-shape[1]
            a = kernel_sizes(n, c, shape, 1000003)
            assert a[1:] == (hw(K(n, c, nu)).get(d, 0),
                             hw(occupied(n, c, nu)).get(d, 0))
            assert a == kernel_sizes(n, c, shape, 1000033)
            print(n, c, shape, "monomials, highest, projected", *a)


if __name__ == "__main__":
    tests()
