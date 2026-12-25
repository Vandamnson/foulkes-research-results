"""Empty-site filtration for L=1. Compare ranks and the regular-sequence dimensions."""
from functools import lru_cache

P = 10009
assert all(P % i for i in range(2, 101))
letters = [(u, d-u) for d in range(23) for u in range(d+1)]
idx = {p: i for i, p in enumerate(letters)}
prefix = [0]
for x, y in letters:
    prefix.append(prefix[-1]+x+y)


@lru_cache(None)
def basis(m, x, y, low=0):
    if x < 0 or y < 0 or prefix[low+m]-prefix[low] > x+y:
        return ()
    if m == 0:
        return ((),) if x == y == 0 else ()
    out = []
    for i in range(low, len(letters)-m+1):
        if prefix[i+m]-prefix[i] > x+y:
            break
        u, v = letters[i]
        if u <= x and v <= y:
            out.extend((i,)+w for w in basis(m-1, x-u, y-v, i+1))
    return tuple(out)


def relations(m, x, y, low):
    for dx, dy in ((1, 0), (0, 1)):
        for w in basis(m, x-dx, y-dy, low):
            result = {}
            for i, k in enumerate(w):
                u, v = letters[k]
                r = idx[u+dx, v+dy]
                if r in w:
                    continue
                j = w[:i]+w[i+1:]
                v = tuple(sorted(j+(r,)))
                result[v] = (-1)**((i-v.index(r)) % 2)
            yield result


def rank(cols):
    pivots = {}
    for v in cols:
        while v:
            i = min(v)
            if i not in pivots:
                f = pow(int(v[i]), -1, P)
                pivots[i] = {k: (int(c)*f) % P for k, c in v.items()}
                break
            z = v[i]
            for k, c in pivots[i].items():
                t = (v.get(k, 0)-z*c) % P
                if t:
                    v[k] = t
                else:
                    v.pop(k, None)
    return len(pivots)


def exact(m, x, y):
    return sum((-1)**(i+j)*len(basis(m, x-i, y-j))
               for i in (0, 1) for j in (0, 1))


def positive(m, x, y):
    cols = list(relations(m, x, y, 0))
    dim = len(basis(m, x, y))-rank([dict(v) for v in cols])
    assert dim == exact(m, x, y)
    # Dimension of positive classes in the full quotient.
    projected = rank([{w: s for w, s in v.items() if w[0] == 0} for v in cols])
    pos = dim-len(basis(m-1, x, y, 1))+projected
    # Dimension obtained by imposing just the relations with positive multipliers.
    only = len(basis(m, x, y, 1))-rank(relations(m, x, y, 1))
    return dim, pos, only


def split(a, x, y):
    dim, ker, _ = positive(a, x, y)
    _, im, restricted = positive(a-1, x, y)
    assert im == restricted and dim == ker+im
    return dim, ker, im


if __name__ == '__main__':
    for a in range(6, 11):
        w, w1 = split(a, a, a), split(a, a+1, a-1)
        det = tuple(s-t for s, t in zip(w, w1))
        print('a', a, 'balanced', w, 'adjacent', w1, 'determinant', det)
        assert min(det) >= 0 and det[0] == sum(det[1:])
    for a in (7, 8, 9):
        for u in range(4):
            for v in range(3):
                split(a, a+1-u, a+1-v)
    print('27 further weight spaces at L=1')
