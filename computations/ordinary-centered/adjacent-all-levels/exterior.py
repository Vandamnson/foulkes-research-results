"""Partial exterior products and the coefficients of the direction sum."""
from itertools import product, combinations_with_replacement
from math import prod

assert __debug__


def wedge(mask, slot):
    bit = 1 << slot
    if bit & mask:
        return 0, 0
    return mask | bit, (-1)**((mask & (bit-1)).bit_count())


def add_tags(v, letters, c, j):
    # Multiply from the left, by successive exterior letters.
    for x in letters:
        u = {}
        for mask, a in v.items():
            for site, weight in enumerate(c):
                new, sign = wedge(mask, x*j+site)
                if sign:
                    u[new] = u.get(new, 0) + a * sign * weight
        v = {m: a for m, a in u.items() if a}
    return v


def directions(j):
    return [tuple(j-1 if i == k else -1 for i in range(j)) for k in range(j)]


def rank(vectors):
    # Rank over a fixed prime, used for the finite examples only.
    p = 1000003
    pivots = {}
    for col in vectors:
        v = {i: a % p for i, a in col.items() if a % p}
        while v:
            i = max(v)
            a = v[i]
            if i not in pivots:
                inv = pow(a, -1, p)
                pivots[i] = {u: value*inv % p for u, value in v.items()}
                break
            for u, b in pivots[i].items():
                nv = (v.get(u, 0) - a*b) % p
                if nv:
                    v[u] = nv
                else:
                    v.pop(u, None)
    return len(pivots)


def hodge():
    checks = 0
    for j, h in ((2, 1), (2, 2), (2, 3), (3, 2), (3, 3), (4, 2)):
        classes = {}
        for mask in range(1 << (j*h)):
            deg = tuple(sum((mask >> (x*j+i)) & 1 for x in range(h)) for i in range(j))
            classes.setdefault(deg, []).append(mask)
        for deg, masks in classes.items():
            one, all_dirs = [], []
            for mask in masks:
                one.append(add_tags({mask: 1}, range(h), directions(j)[0], j))
                vec = {}
                for c in product(range(3), repeat=j):
                    for t, a in add_tags({mask: 1}, range(h), c, j).items():
                        vec[c, t] = a
                all_dirs.append(vec)
            assert rank(one) == rank(all_dirs)
            checks += 1
    return checks


def literal_formula():
    # D=4 omitted letters. Compare direct determinant polarization with the expansion in (9),
    # summing directions before the comparison on each side.
    checks = 0
    for j in (2, 3):
        dirs = directions(j)
        for h in range(4):
            assign = [x for x in combinations_with_replacement(range(j), 4-h)]
            for old in range(1 << (h*j)):
                left = {}
                partial = []
                for c in dirs:
                    partial.append(add_tags({old: 1}, range(h), c, j))
                    for tag, value in add_tags({old: 1}, range(4), c, j).items():
                        left[tag] = left.get(tag, 0)+value
                for sites in assign:
                    w = [sites.count(i) for i in range(j)]
                    R = {t for pp in partial for t in pp}
                    for r in R:
                        out, sign = r, 1
                        for x, i in enumerate(sites, h):
                            out, s = wedge(out, x*j+i)
                            sign *= s
                        rhs = sign*sum(pp.get(r, 0)*prod(c[i]**w[i] for i in range(j))
                                       for pp, c in zip(partial, dirs))
                        assert left.get(out, 0) == rhs
                        checks += 1
    return checks


if __name__ == "__main__":
    print("fixed-degree partial wedge", hodge())
    print("labelled exterior coefficients", literal_formula())
