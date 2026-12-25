"""Signed restrictions at the common-factor orbit, including the pair condition."""
from itertools import permutations, combinations_with_replacement, product
from collections import Counter
from functools import lru_cache


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def words(c):
    if not any(c):
        yield ()
    for i, n in enumerate(c):
        if n:
            for u in words(c[:i]+(n-1,)+c[i+1:]):
                yield (i,)+u


def test(r, g, e, kind, j, t):
    # Base list (product of coordinates,0,...,0). Take j independent
    # linear normal arguments in the j zero components and t vector arguments.
    d = r+g
    B, Z = tuple(range(r)), tuple(range(r, d))
    pure = tuple((z,)*(g+e) for z in Z)
    if kind == "power":
        markers = [pure]
    elif kind == "product":
        markers = [pure+(Z,)]
    elif kind == "extra":
        markers = [pure+(u+Z,) for u in combinations_with_replacement(B, e)]
    else:
        assert kind == "pair" and g == 1 and e == 0
        markers = [((x,), (r,)) for x in B]
    markers = {tuple(sorted(M)) for M in markers}
    length = sum(map(len, next(iter(markers))))+t
    assert length % d == 0
    target = j+length//d
    forms = [u+Z for u in combinations_with_replacement(B, r)]
    perms = {p: sign(p) for p in permutations(range(d))}
    small = {p for p in perms if set(p[r:]) == set(Z)}

    def domain():
        for Q, M in product(product(forms, repeat=j), markers):
            count = Counter(sum(Q+M, ()))
            need = tuple(target-count[i] for i in range(d))
            if min(need) >= 0:
                for w in words(need):
                    yield Q, M, w

    @lru_cache(None)
    def relabel(v, p):
        return tuple(sorted(p[i] for i in v))

    def act(u, p):
        Q, M, w = u
        V = tuple(relabel(m, p) for m in M)
        key = (tuple(relabel(q, p) for q in Q), tuple(sorted(V)), tuple(p[i] for i in w))
        return key, sign(V)*perms[p]

    U = set(domain())
    assert U

    def dimension(group):
        remaining = U.copy()
        total = 0
        while remaining:
            seed = remaining.pop()
            coeff = {}
            zero = False
            for p in (perms if group == "full" else small):
                key, a = act(seed, p)
                if key in U:
                    if coeff.setdefault(key, a) != a:
                        zero = True
            # This is a whole small orbit. In the pair case impose
            # compatibility by additionally relating one swapped orbit.
            if group == "compatible" and kind == "pair":
                Q, M, w = seed
                x = M[0][0]
                if all(q.count(x) == 1 for q in Q):
                    swapped = (Q, M, tuple(x if y == r else r if y == x else y for y in w))
                    assert swapped in U
                    for p in small:
                        key, a = act(swapped, p)
                        if coeff.setdefault(key, a) != a:
                            zero = True
            remaining.difference_update(coeff)
            total += int(not zero)
        return total

    h, compatible, full = map(dimension, ("small", "compatible", "full"))
    assert full == compatible and 0 < full <= h
    print(kind, "r g e j t", r, g, e, j, t, "coordinates", len(U),
          "fixed-mark compatible extended", h, compatible, full)
    return h-full


if __name__ == "__main__":
    losses = [test(3, 1, 0, "pair", j, t) for j, t in [(0, 6), (1, 6), (2, 2), (2, 6)]]
    assert max(losses) > 0
    test(3, 2, 0, "power", 2, 6)
    test(3, 2, 0, "product", 1, 9)
    test(3, 1, 1, "extra", 1, 8)
    test(2, 2, 1, "extra", 1, 7)
