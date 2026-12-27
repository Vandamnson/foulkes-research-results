"""Apply repeated determinants by direct monomial differentiation, with no transfers
commuted past a determinant. One basis specialization for each missing site i."""
from collections import Counter
from math import factorial, perm, prod

assert __debug__


def compositions(d, n):
    if n == 1:
        yield (d,)
        return
    for i in range(d+1):
        for p in compositions(d-i, n-1):
            yield (i,)+p


def add(exponents, d, row, col, amount):
    exponents[d*row+col] += amount


def differentiate(mono, d):
    # Select all nonzero terms in the determinant, by column.
    entries = [[i for i in range(d) if mono[i*d+j]] for j in range(d)]
    word = []
    def extend(j, factor):
        if j == d:
            new = list(mono)
            for k, i in enumerate(word):
                add(new, d, i, k, -1)
            yield tuple(new), factor
            return
        for i in entries[j]:
            if i in word:
                continue
            sign = (-1)**sum(k > i for k in word)
            word.append(i)
            yield from extend(j+1, sign*factor*mono[i*d+j])
            word.pop()
    yield from extend(0, 1)


def expand(a, r, i, beta):
    # Take f = z[i]^r prod_{j != i} y_j[j]^a in the indicated order.
    # W_i after substitution, at coefficient h^beta.
    d = a-1
    b = [0]*(d*d)
    add(b, d, i, i, 1)
    for j in range(d):
        add(b, d, i, j, beta[j])
        if j != i:
            add(b, d, j, i, 1)
            add(b, d, j, j, a-1)
    scale = (-1)**i*r*a**(a-2)*factorial(r-1)//prod(map(factorial, beta))
    current = {tuple(b): scale}
    for _ in range(r):
        result = Counter()
        for w, value in current.items():
            for z, delta in differentiate(w, d):
                result[z] += value*delta
        current = {k: v for k, v in result.items() if v}
    return current


def predicted(a, r, i, beta):
    d, c = a-1, a-r
    others = [j for j in range(d) if j != i]
    if any(beta[j] > 1 for j in others):
        return {}
    I = [j for j in others if beta[j]]
    coef = (-1)**len(I)*perm(r, 1+len(I))
    # delta_i on f_i uses basis coordinates in the order of the Y slots.
    scalar = (-1)**i*factorial(r)*perm(a, r)**(a-2)
    mono = [0]*(d*d)
    for j in others:
        add(mono, d, j, j, c)
        if j not in I:
            add(mono, d, j, i, 1)
            add(mono, d, j, j, -1)
            scalar *= c
    return {tuple(mono): coef*scalar}


if __name__ == "__main__":
    for a, r in [(4, 3), (5, 3), (6, 3), (7, 3), (6, 5), (7, 5), (8, 5), (8, 7)]:
        total = active = 0
        for beta in compositions(r-1, a-1):
            for i in range(a-1):
                left = expand(a, r, i, beta)
                right = predicted(a, r, i, beta)
                assert left == right, (a, r, i, beta, left, right)
                total += 1
                active += bool(left)
        print("a", a, "r", r, "direct determinants", total, "nonzero", active)
