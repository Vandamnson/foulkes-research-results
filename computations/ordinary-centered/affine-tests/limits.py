"""Check the separators and the special fiber in the examples by exact reduction."""

from itertools import product


def add(table, key, value):
    table[key] = table.get(key, 0) + value
    if not table[key]:
        del table[key]


def image(poly, model, center):
    """Return signed coefficients on t, X_i,Y_i,X_j,Y_j after reduction."""
    out = {}
    for word, coeff in poly.items():
        slots = [list(word[:2]), list(word[2:])]
        power = 0
        for i, (x, y) in enumerate(slots):
            if i == center:  # center (0,t) or (0,1)
                if x:
                    break
                if model == "moving":
                    power += y
                slots[i] = [0, 0]
            elif model == "vertical":  # X, Y^2
                if x or y >= 2:
                    break
            elif y:
                break
            elif model == "moving":  # Y, X^2-t X
                if x:
                    power += x-1
                    slots[i][0] = 1
            elif model == "triple":
                if x >= 3:
                    break
            elif model == "double":
                if x >= 2:
                    break
            else:
                raise ValueError(model)
        else:
            add(out, (power, *slots[0], *slots[1]), coeff)
    return out


def check():
    collision = {(2, 0, 1, 0): 1, (1, 0, 2, 0): -1}
    conflict = {(0, 2, 1, 0): 1, (0, 1, 2, 0): -1}
    tangent = {(0, 1, 0, 1): 1}
    for f in (collision, conflict, tangent):
        assert all(not image(f, "moving", c) for c in (None, 0, 1))
        assert not image(f, "double", None)
    assert image(collision, "triple", None)
    assert image(conflict, "double", 0)
    assert image(tangent, "vertical", None)
    print("triple-root obstruction", image(collision, "triple", None))
    print("incompatible center", image(conflict, "double", 0))
    print("transverse tangent", image(tangent, "vertical", None))
    count = 0
    for word in product(range(7), repeat=4):
        single = {word: 1}
        for c in (None, 0, 1):
            special = {k: v for k, v in image(single, "moving", c).items() if k[0] == 0}
            # At t=0 the center becomes (0,0), a permitted specialization
            # from each copy of the double-root quotient.
            target = image(single, "double", None)
            if c is not None:
                target = {k: v for k, v in target.items()
                          if k[1+2*c] == k[2+2*c] == 0}
            assert special == target
            count += 1
    print("monomial specializations", count)


if __name__ == "__main__":
    check()
