"""Exact degree and inverse checks on synthetic inputs to Promotion and Proof."""
from collections import Counter
from itertools import product, accumulate
from random import Random


def promote(a, s, counts, limit):
    g, j, q = len(counts), sum(counts), a + s
    assert 1 <= g <= s and j <= a and limit >= s * (s - 1) // 2
    old = list(zip(range(s - g, s), counts))
    tiny, donors, carry = [], [], 0
    for d, number in old:
        slots = number + carry
        carry = 0 if j <= limit else max(slots - d, 0)
        if d == s - 1:
            carry = max(j - limit, 0)
        assert 0 <= carry <= max(slots - d, 0)
        tiny.extend([d] * (slots - carry))
        donors.append(q - carry)
    assert min(donors) >= s + a - j and max(donors) <= q
    assert len(tiny) == min(j, limit)
    assert sum(tiny + donors) + s * carry == g * q + sum(d * n for d, n in old)
    return tiny + donors


n = 0
for s in range(2, 8):
    for g in range(1, s + 1):
        for counts in product(range(5), repeat=g):
            for limit in (s * (s - 1) // 2, s * (s - 1) // 2 + 2):
                if sum(counts) <= 24:
                    promote(24, s, counts, limit)
                    n += 1
print('exhaustive short promotion lists', n)


def margin(initial, final, v, t):
    def sums(degrees):
        return list(accumulate(sorted(degrees, reverse=True)))
    x, y = sums(initial), sums(final)
    assert len(x) == len(y) and x[-1] == y[-1]
    assert min(u - w for u, w in zip(x[:-1], y[:-1])) * 3 * t >= v


def remove(values, entries):
    values = values.copy()
    for e in entries:
        values.remove(e)
    return values


def undo(beta, counts, a, s, limit, fresh, u, selected):
    # Large range: selected is the number taken, not the old degree.
    rest = remove(beta, fresh)
    raised = [x + (x > u) for x in rest]
    delta = sum(raised) - sum(rest)
    x = [fresh[0] - delta] + fresh[1:]
    labels = promote(a, s, counts, limit)
    if selected:
        raised.append(sum(x) - sum(labels))
    else:
        assert sum(x) == sum(labels)
    return sorted(raised), x


def sample(rng, w, t, v):
    c = w // t
    x = rng.sample(range(c - v // (40*t*t), c + v // (40*t*t) + 1), t-1)
    x.append(w - sum(x))
    assert all(10 * abs(t * y - w) <= v for y in x)
    return x


def check(seed, small, forced):
    rng = Random(seed)
    s = rng.randint(2, 6)
    g = rng.randint(1, s)
    limit = s * (s-1) // 2 + rng.randint(0, 5)
    a = 10**12 + seed if small else 10**10 + seed
    q = a + s
    cap = 10000
    if small:
        k = rng.randint(10**7, 2*10**7)
        j = a - k
        tail = [rng.randrange(12) for _ in range(g-1)]
        counts = [j - sum(tail)] + tail
        scale = k + s + 10**6
        alpha = [rng.randint(cap+1, scale-1) for _ in range(28)]
        if forced:
            alpha += [scale, scale]
        else:
            alpha = [min(x, k) for x in alpha]
        alpha += alpha[:2]
    else:
        j = 1 if seed % 3 == 0 else rng.randint(1, a // 3)
        parts = [0] + sorted(rng.randrange(j+1) for _ in range(g-1)) + [j]
        counts = [y-x for x, y in zip(parts, parts[1:])]
        alpha = [rng.randint(cap+1, q//2) for _ in range(30)]
        if forced:
            alpha += [q] * 3 + [q-1, q-2, q-4]
    labels = promote(a, s, counts, limit)
    v = max(labels + alpha)
    selected = alpha[:2] if small else []
    if v not in selected + labels:
        selected.append(v)
    replace = labels + selected
    t = len(replace)
    old = remove(alpha, selected)
    u = q
    if q in old:
        u -= 1
        while u+1 in old:
            u -= 1
    shifted = [y - (y > u) for y in old]
    delta = sum(old) - sum(shifted)
    assert len(set(shifted)) == len(set(old))
    for _ in range(100):
        x = sample(rng, sum(replace), t, v)
        if len(set(x)) != t:
            continue
        fresh = [x[0]+delta] + x[1:]
        if len(set(fresh)) == t and not set(fresh).intersection(shifted):
            break
    else:
        raise AssertionError
    assert min(fresh) > cap and max(fresh) < u
    if small:
        # Create collisions with several old groups on purpose.
        common = [y for y in x for _ in range(rng.randrange(1, 6))]
        alpha += common
        shifted += common
        assert v == max(labels + alpha) and max(Counter(shifted).values()) <= 10**4*t*t
        margin(replace+common, x+common, v, t)
    else:
        margin(replace, x, v, t)
    beta = sorted(shifted + fresh)
    assert sum(beta) == sum(alpha + labels) and q not in beta
    assert a + g - len(beta) == a - min(j, limit) - len(alpha)
    if small:
        assert sorted(remove(beta, fresh) + selected) == sorted(alpha)
    else:
        assert undo(beta, counts, a, s, limit, fresh, u, len(selected)) == (sorted(alpha), x)
    return int(bool(delta)), len(selected)


for small in (False, True):
    table = Counter(check(seed, small, seed % 2 == 0) for seed in range(4000))
    print('small range' if small else 'large range', 'by (shift used, selected count)', sorted(table.items()))
