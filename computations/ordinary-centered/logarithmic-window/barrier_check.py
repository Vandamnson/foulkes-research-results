"""Exact checks for Barrier.md and Gram.md. Python 3 standard library only.

The checks cover finite instances of the local identities and estimates.
They do not certify the asymptotic probability argument. Run without -O.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations, product
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

# Symmetric two by two matrices are represented by (top left, cross, bottom right).
I = (Q(1), Q(0), Q(1))
ZERO = (Q(0), Q(0), Q(0))
DIRECTIONS = ((1, 0), (0, 1), (1, 1), (2, -1), (3, 4))


def scale(c, a):
    return tuple(c * x for x in a)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def det(a):
    x, y, z = a
    return x * z - y * y


def is_psd(a):
    return a[0] >= 0 and a[2] >= 0 and det(a) >= 0


def inverse(a):
    x, y, z = a
    assert x > 0 and det(a) > 0
    return scale(1 / det(a), (z, -y, x))


def trace(a):
    return a[0] + a[2]


def trace_product(a, b):
    return a[0] * b[0] + 2 * a[1] * b[1] + a[2] * b[2]


def apply(a, v):
    d, e = v
    return a[0] * d + a[1] * e, a[1] * d + a[2] * e


def dot(v, w):
    return sum(x * y for x, y in zip(v, w))


def form(a, v):
    return dot(v, apply(a, v))


def matrices(first, bulk):
    a = [tuple(map(Q, row)) for row in first]
    rest = I
    for x in a:
        rest = sub(rest, x)
    a.append(scale(Q(1, bulk), rest))
    assert all(is_psd(x) and trace(x) > 0 for x in a)
    assert {det(x) == 0 for x in a} == {True, False}
    # These first two rank-one matrices do not commute.
    x, y = a[:2]
    assert x[1] * (y[2] - y[0]) != y[1] * (x[2] - x[0])
    return tuple(a), (1,) * len(first) + (bulk,)


def moment_tree(a, initial, rho, D, r0, M=None):
    """Visit every possible deletion, merging only identical matrix copies.

    Check the local square bound with no pin and every single feasible pin.
    Counts of paths use the exact number of identical choices at each step.
    """
    h = sum(initial)
    assert h > r0 > D
    if M is not None:
        assert D == (5 + 2 * M) * 2
        assert D <= (1 - rho) * r0
    counts = Counter()
    current = {initial: 1}
    while current:
        nxt = defaultdict(int)
        for alive, paths in current.items():
            r = sum(alive)
            beta = Q(r - D, h - D)
            S = ZERO
            for c, b in zip(alive, a):
                S = add(S, scale(c, b))
            if r == h:
                assert S == I and paths == 1
            X = inverse(sub(S, scale(rho * beta, I)))
            counts["states"] += 1
            if r == r0 or (M is not None and beta * trace(X) > 2 * M):
                counts["leaves"] += 1
                counts["paths"] += paths
                continue
            old = beta - Q(1, h - D)
            Xp = inverse(sub(S, scale(rho * old, I)))
            assert is_psd(sub(X, Xp))

            u = [trace_product(Xp, b) for b in a]
            assert dot(alive, u) == 2 + rho * old * trace(Xp)
            if M is not None:
                assert dot(alive, u) <= 2 * (1 + M)
            q = [max(Q(0), 1 - x) ** 2 for x in u]
            eligible = []
            for i, c in enumerate(alive):
                if not c:
                    continue
                if not q[i]:
                    counts["blocked"] += 1
                    continue
                child = list(alive)
                child[i] -= 1
                nxt[tuple(child)] += paths * c
                Xi = inverse(sub(sub(S, a[i]), scale(rho * old, I)))
                assert is_psd(sub(Xi, Xp))
                eligible.append((i, Xi))
                counts["transitions"] += 1
            m = r - D
            for v in DIRECTIONS:
                xp = apply(Xp, v)
                x, y, base = dot(v, xp), dot(xp, xp), form(X, v)
                assert x + rho * y / (h - D) <= base
                z = [form(b, xp) for b in a]
                assert dot(alive, z) == x + rho * old * y
                costs = [Q(0) for _ in a]
                for i, Xi in eligible:
                    w = form(Xi, v) - x
                    assert 0 <= w <= z[i] / (1 - u[i])
                    assert z[i] <= x * u[i]
                    charge = q[i] * (2 * x * w + w * w)
                    assert charge <= 2 * (1 - u[i]) * x * z[i] + z[i] ** 2
                    assert charge <= 2 * x * z[i]
                    costs[i] = q[i] * (x + w) ** 2
                    counts["increments"] += 1
                bounds = (x * x + 2 * x * (x + rho * old * y) / m,
                          (beta / old * (x + rho * y / (h - D))) ** 2,
                          (beta / old * base) ** 2)

                assert bounds[0] <= bounds[1] <= bounds[2]
                rate, total = dot(alive, q), dot(alive, costs)
                for pin in [None] + [i for i, c in enumerate(alive) if c]:
                    den = rate - (q[pin] if pin is not None else 0)
                    num = total - (costs[pin] if pin is not None else 0)
                    assert m <= den <= r
                    assert num <= den * bounds[0]
                    assert old ** 2 * num <= den * (beta * base) ** 2
                    counts["conditional"] += 1
        current = nxt
    return counts


def deletion_checks():
    # For a small full tree use a stronger barrier relaxation. Here delta and
    # D are only test parameters for the local algebra. The proof of the
    # one-step inequality requires sum q_i >= r-D, checked at every node.
    small = ((2, 0, 0), (1, 1, 1), (0, 0, 2), (1, -1, 1),
             (2, 1, 2), (2, -1, 2), (3, 0, 1), (1, 0, 3),
             (1, 0, 1), (1, 0, 1))
    a, sizes = matrices([scale(Q(1, 15), x) for x in small], 1)
    counts = moment_tree(a, sizes, Q(1, 10), D=6, r0=7)
    assert counts["paths"] == 11 * 10 * 9 * 8
    print("small exact deletion tree", dict(counts))
    coupling_checks(a)

    # Also use the actual small-delta formulas with many identical copies.
    # Three classes of high initial leverage test the zero-rate branch.
    eta, M, A = Q(1, 20), 20000, 10 ** 13
    delta = eta / 10
    D = (5 + 2 * M) * 2
    r0 = A * D + 1
    h = r0 + 6
    alpha = Q(1, h)
    assert 0 < alpha < 1 and alpha * h == 1

    special = ((1, 0, 0), (1, -1, 1), (2, 1, 2), (0, 0, 2),
               (3, -1, 1), (60, 0, 0), (50, 50, 50), (50, 0, 50))
    a, sizes = matrices([scale(Q(1, 10000), x) for x in special],
                        h - len(special))
    counts = moment_tree(a, sizes, 1 - delta, D, r0, M)
    assert counts["blocked"] and counts["paths"] > 0
    counts["path_digits"] = len(str(counts.pop("paths")))
    print("grouped exact deletion tree", dict(counts))


def clock_path(a, thresholds, pin=None):
    # Exercise the memoryless coupling deterministically, using rational
    # thresholds and the same affine barrier as the small tree.
    h, D, r0, rho = len(a), 6, 7, Q(1, 10)
    alive = set(range(h))
    rates = [Q(0)] * h
    elapsed = Q(0)
    S = I
    path = []
    while len(alive) > r0:
        old = Q(len(alive) - D - 1, h - D)
        Xp = inverse(sub(S, scale(rho * old, I)))
        q = [max(Q(0), 1 - trace_product(Xp, b)) ** 2 for b in a]
        dt, chosen = min(((thresholds[i] - rates[i]) / q[i], i)
                         for i in alive if i != pin and q[i])
        assert dt > 0
        path.append((elapsed, dt, chosen, tuple(q)))
        for i in alive:
            rates[i] += q[i] * dt
            assert rates[i] <= elapsed + dt
            if i != pin:
                assert rates[i] <= thresholds[i]
        assert rates[chosen] == thresholds[chosen]
        elapsed += dt
        alive.remove(chosen)
        S = sub(S, a[chosen])
    return path



def delay_time(path, i, delay):
    accrued = Q(0)
    for start, dt, chosen, q in path:
        speed = 1 - q[i]
        if accrued + dt * speed >= delay:
            return start + (delay - accrued) / speed
        accrued += dt * speed
        if chosen == i:
            break
    return None


def coupling_checks(a):
    counts = Counter()
    h = len(a)
    for offset in range(h):
        thresholds = [Q(2 + ((i + offset) % h) ** 2, 79) for i in range(h)]
        path = clock_path(a, thresholds)
        for i in range(h):
            pinned = clock_path(a, thresholds, i)
            for event, alternate in zip(path, pinned):
                if event[2] == i:
                    assert alternate[0] == event[0] and alternate[1] >= event[1]
                    assert alternate[3] == event[3]
                    break
                assert event == alternate
            counts["couplings"] += 1
            for delay in (Q(1, 200), Q(1, 50), Q(1, 5)):
                tau = delay_time(path, i, delay)
                if tau is None:
                    counts["not_reached"] += 1
                    continue
                assert tau == delay_time(pinned, i, delay)
                assert delay <= tau <= thresholds[i] + delay
                counts["thresholds"] += 1
    assert counts["thresholds"] and counts["not_reached"]
    print("pinned clock paths", dict(counts))



def polynomial_product(a, b):
    out = defaultdict(int)
    for i, ci in a.items():
        for j, cj in b.items():
            out[add(i, j)] += ci * cj
    return {mon: c for mon, c in out.items() if c}


def minor(L, width, cols):
    out = {}
    for p in permutations(cols):
        inv = sum(x > y for i, x in enumerate(p) for y in p[i + 1:])
        mon = [0] * (L * width)
        for i, j in enumerate(p):
            mon[i * width + j] = 1
        out[tuple(mon)] = (-1) ** inv
    return out


def highest_polynomial(shape, width):
    L = len(shape)
    poly = {(0,) * (L * width): 1}
    for col in range(shape[0]):
        height = sum(x > col for x in shape)
        # Change column sets as well as the heights.
        cols = tuple((col + j) % width for j in range(height))
        poly = polynomial_product(poly, minor(L, width, cols))
    return poly


def norm_moments(poly, width, row):
    # Orthogonality of complex monomials gives the factorial norms.
    # Expand (sum |X_{row,j}|^2)^r directly and integrate term by term.
    values = [0] * 4
    for mon, c in poly.items():
        base = c * c * prod(factorial(j) for j in mon)
        values[0] += base
        indices = range(row * width, (row + 1) * width)
        for r in range(1, len(values)):
            for choice in product(indices, repeat=r):
                term = base
                for k, i in enumerate(choice):
                    term *= mon[i] + 1 + choice[:k].count(i)
                values[r] += term
    return tuple(values)


def gram_checks():
    counts = Counter()
    for L in (1, 2, 3):
        for width in (L, L + 1):
            for ascending in combinations_with_replacement(range(5), L):
                shape = ascending[::-1]
                poly = highest_polynomial(shape, width)
                assert poly
                counts["types"] += 1
                counts["monomials"] += len(poly)
                for row in range(L):
                    moments = norm_moments(poly, width, row)
                    a = width + shape[row]
                    for d, value in enumerate(moments):
                        assert value == moments[0] * prod(range(a, a + d))
                        if d > 0:
                            counts["moments"] += 1
                            counts["last_row"] += int(row == L - 1)
                            counts["rectangle"] += int(shape[0] == shape[-1])
    # For 0<z<1 use -log(1-z)<=z+z^2/[2(1-z)] and
    # -log(1+z)<=-z+z^2/2. These suffice for the constants in Gram.
    z = Q(1, 20)
    assert Q(91, 100) * (z + z*z/(2*(1-z))) - Q(97, 100)*z <= -Q(1, 600)
    z = Q(1, 500)
    gap = Q(4, 1000)
    assert z + z*z/(2*(1-z)) - z*(1+gap) <= -Q(1, 200000)
    assert -z + z*z/2 + z*(1-gap) <= -Q(1, 200000)
    assert Q(99, 100) * Q(98, 100) > Q(97, 100)
    print("polynomial Gaussian moments", dict(counts))
    print("Gram Chernoff exponents at least 1/600 locally and 1/200000 globally")


if __name__ == "__main__":
    deletion_checks()
    gram_checks()
