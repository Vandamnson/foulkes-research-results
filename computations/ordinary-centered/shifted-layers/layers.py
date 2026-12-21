"""Finite tests for the alignment, the anchors and the layer cost."""
from itertools import permutations, product
from math import factorial


def image(p, s):
    return {p[i] for i in s}


def aligned(p, t, a, c):
    # Compare two layers in the labels a and c, using actual transversals.
    h = len(p)
    for bit in range((h-1).bit_length()):
        left = [a[p[i]] for i in range(h) if (a[i] >> bit) & 1]
        right = [c[t[i]] for i in range(h) if not (c[i] >> bit) & 1]
        if len(set(left+right)) != h:
            return False
    return True


pairs = central = partial = 0
for h in range(3, 9):
    e = tuple(range(h))
    cycle, swap = e[1:]+(0,), (1, 0)+e[2:]
    if h <= 5:
        for p, t in product(permutations(e), repeat=2):
            assert aligned(p, t, e, e) == (p == t)
            pairs += 1
    for p in permutations(e):
        assert (aligned(p, p, e, cycle) and aligned(p, p, e, swap)) == (p == e)
        central += 1
        for cut in range(1, h):
            bits = [{j for j in range(cut) if j >> k & 1}
                    for k in range((h-1).bit_length())]
            ok = all(image(p, s) == s for s in [set(range(cut))]+bits)
            assert ok == (p[:cut] == e[:cut])
            partial += 1
print("Bit alignment pairs, anchor permutations, partial restrictions:", pairs, central, partial)

total = wrap_count = 0
for h, d, base in [(3, 6, 2), (4, 5, 2), (5, 5, 3), (6, 5, 4)]:
    e = tuple(range(h))
    # The final base layers have been aligned and fixed by the anchors.
    powers = [1]
    while powers[-1]*base < h:
        powers.append(powers[-1]*base)
    for start in product(permutations(e), repeat=d-base):
        rows = start+(e,)*base
        passed = True
        for a in powers:
            v = [i//a % base for i in e]
            weighted = sq = 0
            for s in range(d):
                ids = [(s-v[x]) % d for x in e]
                out = [rows[j][x] for x, j in enumerate(ids)]
                passed &= len(set(out)) == h
                for x, w in enumerate(out):
                    if ids[x]+v[x] >= d:
                        assert w == x
                        wrap_count += 1
                    weighted += s*(v[w]-v[x])
                    sq += (v[w]-v[x])**2
            assert 2*weighted == -sq
        assert passed == all(row == e for row in rows)
        total += 1
print("Schedules, wrapped summands:", total, wrap_count)

comparisons = 0
for base, r, q in [(2, 2, 4), (3, 1, 4), (2, 1, 5)]:
    for j in range(base**r):
        for p in range(r):
            v = j//base**p % base
            for size in range(1, q+1):
                for dest in product(range(base**r), repeat=size):
                    def cost(s, x):
                        diff = s-x
                        bad = 0
                        if 0 <= diff < base*r:
                            pos, digit = divmod(diff, base)
                            bad = int(dest[x]//base**pos % base != digit)
                        return 1+(q+1)*diff*diff+bad
                    shift = p*base+v
                    assert shift+size <= 2*q
                    scores = [sum(cost(shift+i, x) for i, x in enumerate(perm))
                              for perm in permutations(range(size))]
                    assert scores.count(min(scores)) == 1 and min(scores) == scores[0]
                    want = size*(1+(q+1)*shift*shift)
                    assert (scores[0] == want) == all(t//base**p % base == v for t in dest)
                    comparisons += factorial(size)
print("Increasing assignment comparisons including partial batches:", comparisons)
