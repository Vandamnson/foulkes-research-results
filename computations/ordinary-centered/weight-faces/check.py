"""Finite consistency checks for Proof.md, using only the standard library."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement as cwr, permutations
from math import comb


def powers(items):
    return tuple(sorted(items))


def allowed(q, slot):
    return (q + sum(i < 0 for i in slot)) % 2 == 0


def legal(q, slots):
    for slot, count in Counter(map(powers, slots)).items():
        odds = [i for i in slot if i < 0]
        if len(set(odds)) != len(odds) or (count > 1 and not allowed(q, slot)):
            return False
    return True


def change(slots, k, src, dst):
    ans = list(slots)
    row = list(ans[k])
    row.remove(src)
    row.append(dst)
    ans[k] = tuple(row)
    return ans


def tally(slots):
    return Counter(x for m in slots for x in m)


def intervals(n, l):
    return [tuple((i + j) % n + 1 for j in range(l)) for i in range(n)]


def special(h, s):
    return [(i + 1,) * (s - r) + tuple(range(-1, -r - 1, -1))
            for i, r in enumerate(h)]


def early(a, g, t, h, old):
    """Check legal moves under the local hypotheses of Section 3."""
    b, q, s = a + g, a + g + t, t + g
    X = tuple(range(1, g + 1))
    rows = [X + m for m in old] + special(h, s)
    if h[0] == 0:
        if q % 2 == 1 and t and (g, t) != (1, 1):
            assert legal(q, rows)
            # It is enough to check one old slot for each letter.
            for z in tally(old):
                k = next(k for k in range(a) if z in old[k])
                assert legal(q, change(rows, k, z, 1))
            if g > 1:
                assert legal(q, change(rows, 0, g, 1))
            return "first even"
        return None
    if any(tally(old)[-j] == a for j in range(1, h[0] + 1)):
        return None  # forced odd column
    k = next(k for k in range(a) if -1 not in old[k])
    if legal(q, rows):
        if any(legal(q, change(rows, k, i, -1)) for i in X):
            return "first odd"
        assert g == 2 and h == (t + 1, t + 1) and b % 2 == 0
        prefix = special(h, s)[0][1:]
        lower = [z for z in tally(old) if z not in prefix]
        if not lower:
            return None  # ruled out by the sign argument
        z = lower[0]
        j = next(i for i in range(a) if z in old[i])
        assert legal(q, change(rows, j, z, 1))
        assert legal(q, change(change(rows, a, 1, z), k, 2, -1))
        return "two fresh repair"
    assert g == 1 and h[0] == t and b % 2 == 1
    H = special(h, s)[0][1:]
    assert sum(powers(H) == powers(m) for m in old) == 1
    lower = [z for z in tally(old) if z not in H]
    for j, O in enumerate(old):
        if j == k and a >= 3:
            continue
        for z in O:
            if z in H:
                continue
            fixed = change(change(rows, a, 1, z), j, z, 1)
            assert legal(q, fixed) and tally(fixed) == tally(rows)
            if legal(q, change(fixed, k, 1, -1)):
                return "one fresh repair"
    if a == 2:
        assert t == 1
        return "second exception"
    assert len(lower) == 1 and lower[0] > 0
    z = lower[0]
    D = tally(old)[z]
    assert D >= a - 1
    alt = [(1,) + H, (z,) + H] + [(1, 1) + H[:-1]] * (a - 1)
    assert legal(q, alt)
    return "one lower even"


def check_early():
    counts = Counter()
    for a in range(2, 5):
        for g in range(1, 4):
            for t in range(3):
                s, q = t + g, t + a + g
                for h in cwr(range(s), g):
                    k = max(h[-1], min(t + 1, 3))
                    alphabet = list(range(-k, 0)) + [g + 1, g + 2]
                    types = [m for m in cwr(alphabet, t) if legal(q, [m])]
                    for old in cwr(types, a):
                        if not legal(q, old):
                            continue
                        kind = early(a, g, t, h, old)
                        if kind:
                            counts[kind] += 1
    print("Section 3 local constructions", dict(sorted(counts.items())))


def mixed(a, g, t, h, K):
    """Check the incidence counts and both modifications of Section 4."""
    f = len(h)
    b, q, s = a + g, a + g + t, t + g
    G, B, D = g - f, b - f, K - t
    N = min(D, B)
    E, eps = B - N, b % 2
    X = tuple(range(1, f + 1))
    H = tuple(range(-1, -t - 1, -1))
    Y = lambda j: -t - j
    z = f + 1
    marked_part = tuple(Y(j) for j in range(N + 1, D + 1)) + (z,) * (f - D + N)
    extra_part = X + (Y(1),) * eps + (z,) * (G - eps)
    cycle = intervals(N, G)

    def create(marks):
        slots = special(h, s)
        for i, C in enumerate(cycle):
            slots.append(H + tuple(map(Y, C)) + (marked_part if i in marks else X))
        slots.extend([H + extra_part] * E)
        assert len(slots) == b and all(len(slot) == s for slot in slots)
        assert legal(q, slots)
        occ = tally(slots)
        if K == q:
            assert occ[z] == 0
        for i, r in enumerate(h):
            assert occ[i + 1] == q - r
        for j in range(1, K + 1):
            assert occ[-j] == g - sum(r < j for r in h) + a * (j <= t) + E * eps * (j == t + 1)
        return slots

    i = N - G
    marks = [j for j in range(N) if j != i][:G]
    slots = create(marks)
    assert legal(q, change(slots, f + i, 1, Y(1)))
    if g > N:
        marks, i = list(range(G)), 0
    elif G >= 2:
        i = next(j for j, C in enumerate(cycle) if g in C)
        marks = [0, i] + [j for j in range(1, N) if j != i][:G - 2]
    else:
        i = g - 1
        marks = [i] if f == 1 and h[0] == t else [0]
    slots = create(marks)
    assert legal(q, change(slots, f + i, Y(g), 1))


def check_mixed():
    count = 0
    for a in range(2, 8):
        for g in range(2, 7):
            for f in range(1, g):
                for t in range(4):
                    for h in cwr(range(t + g), f):
                        for K in range(t + g, a + g + t + 1):
                            mixed(a, g, t, h, K)
                            count += 1
    print("Section 4 incidences and both modifications", count)


def check_prefixes():
    count = 0
    for a in (3, 5, 7, 9):
        for g in range(1, 8):
            for t in range(7):
                if g == 1 and t < 2:
                    continue
                b, s, q = a + g, g + t, a + g + t
                for K in range(s, q):
                    L, N, m = K - s, K - t, q - K
                    if L == 0:
                        tail = [1 + i % N for i in range(1, b)] if g > 1 else [1] * a
                        holes = [()] + [(t + j,) for j in tail]
                    else:
                        holes = [tuple(t + j for j in I) for I in intervals(N, L)]
                        omit = tuple(range(t + 2, t + L + 3)) if g >= 2 else tuple(range(t + 1, K + 1))
                        holes.extend([omit] * m)
                        if g == 1:
                            holes[-1] = (t,) + tuple(range(t + 3, K + 1))
                    rows = [tuple(-j for j in range(1, K + 1) if j not in U) + (1,) * (len(U) - L)
                            for U in holes]
                    assert legal(q, rows) and len(rows) == b and all(len(R) == s for R in rows)
                    for r in range(1, K + 1):
                        missing = sum(j <= r for U in holes for j in U)
                        lower = max(r, a * (r - t) + (g == 1 and r == t + 1))
                        assert missing < lower
                    count += 1
    print("Section 5 initial odd prefix constructions", count)


def check_pure():
    count = 0
    for a in range(2, 8):
        for b in range(a + 1, 10):
            for q in range(b, 11):
                degrees = [tuple(reversed(h)) for h in cwr(range(1, a + 1), q)
                           if sum(h) == a * b and not (a % 2 and b == a + 1 and h.count(a) >= b - 1)]
                for inside in cwr(range(4), q - 2):
                    u = (3,) + tuple(reversed(inside)) + (0,)
                    val = sorted((sum(u[j] for j in A) for A in combinations(range(q), a)), reverse=True)
                    support = sum(val[:b]) if a % 2 else b * val[0]
                    for d in degrees:
                        assert support > sum(x * y for x, y in zip(u, d))
                        count += 1
    print("Section 5 pure odd direct support comparisons", count)


if __name__ == "__main__":
    check_mixed()
    check_prefixes()
    check_pure()
    check_early()
