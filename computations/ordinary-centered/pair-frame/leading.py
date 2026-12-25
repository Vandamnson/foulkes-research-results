"""Triple contraction determinants and multiplication in the leading component."""
from itertools import combinations_with_replacement
from pivots import setup, eval_q, op


def specialized(z, i, j):
    # On order zero, B kills pairs. Evaluate them as soon as a triple is hit.
    terms = []
    for mon, c in z.items():
        for k, site in enumerate(mon):
            x = eval_q(op.der({(site,): 1}, 'K', i, j))
            if x:
                terms.append(({mon[:k]+mon[k+1:]: 1}, c*(-1)**k*x))
    return op.combine(terms)


def all_triples():
    setup(3)
    triples = [op.site(w, (0, 1, 2)) for w in combinations_with_replacement(range(3), 4)]
    assert len(triples) == 15
    z = op.times(*triples)
    for j in range(3):
        for i in range(3):
            z = specialized(z, i, j)
    assert len(z) == 1
    mon, c = next(iter(z.items()))
    assert len(mon) == 6 and abs(c) == 4**3
    print("full wedge, nine contractions at a frame, remaining factors", len(mon),
          "signed coefficient", c)


def order(mon):
    return sum(max(0, 2-len(rows)) for _, pos, rows in mon)


def apply(z):
    for j in range(3):
        z = op.der(z, 'K', 0, j)
    return z


def test_product():
    setup(3)
    omega = op.times(*(op.site((0, 0, i, i), (0, 1, 2)) for i in range(3)))
    empty = op.site((0,), ())
    single = op.site((0, 1), (1,))
    pair = op.site((0, 1, 2), (0, 1))
    for t, raw in [(0, omega), (1, op.times(omega, single)),
                   (2, op.times(omega, empty)), (3, op.times(omega, empty, single))]:
        x = apply(op.times(raw, pair))
        y = op.times(pair, apply(raw))
        assert all(not op.der(x, 'K', 0, j) for j in range(3))
        assert min(map(order, x)) == min(map(order, y)) == t
        delta = op.combine([(x, 1), (y, -1)])
        assert delta and min(map(order, delta)) > t
        print("order", t, "terms", len(x), "difference terms", len(delta),
              "first discrepancy", min(map(order, delta)))


if __name__ == "__main__":
    all_triples()
    test_product()
