"""Exhaustively alternate small blocks. A color is a core monomial index."""
from collections import Counter
from itertools import permutations


def sign(p):
    return (-1)**sum(y < x for i, x in enumerate(p) for y in p[i+1:])


def hook(blocks):
    n = sum(j-1 for j, c in blocks)
    out = Counter()
    for perm in permutations(range(1, n+1)):
        h = 0
        s = sign(perm)
        mon = []
        for j, c in blocks:
            letters = perm[h:h+j-1]
            h += j-1
            mon.append((j, c, (0,)+tuple(sorted(letters))))
            s *= sign(letters)
        out[tuple(sorted(mon))] += s
    return out


def raising(f, a, b):
    out = Counter()
    for mon, val in f.items():
        for idx, (j, c, rows) in enumerate(mon):
            if b not in rows or a in rows:
                continue
            new = tuple(a if i == b else i for i in rows)
            m = list(mon)
            m[idx] = j, c, tuple(sorted(new))
            out[tuple(sorted(m))] += val*sign(new)
    return any(out.values())


for blocks in ([(2, 0), (2, 1), (4, 0)], [(4, 0), (4, 1)],
               [(2, 1), (6, 0)], [(2, 0), (2, 1), (2, 2), (4, 1)]):
    f = hook(blocks)
    k = 1+sum(j-1 for j, c in blocks)
    assert any(f.values())
    assert not any(raising(f, i, i+1) for i in range(k-1))
    print("degrees", [i for i, c in blocks], "terms", len(f), "highest checked")
    for i in range(len(blocks)-1):
        if blocks[i][0] != blocks[i+1][0]:
            continue
        alt = list(blocks)
        alt[i], alt[i+1] = alt[i+1], alt[i]
        swapped = hook(alt)
        assert f == Counter({m: -v for m, v in swapped.items()})
        alt[i] = alt[i+1]
        assert not any(hook(alt).values())


total = 0
for a in permutations(range(4)):
    for b in permutations(range(4)):
        coeff = 1
        for mask in (0, 1, 2):
            q = [b[i] if i & mask else a[i] for i in range(4)]
            r = [a[i] if i & mask else b[i] for i in range(4)]
            if len(set(q)) < 4 or len(set(r)) < 4:
                coeff = 0
                break
            coeff *= sign(q)*sign(r)
        assert coeff == int(a == b)
        total += coeff
print("two-block cubic evaluation", total)
assert total == 24
