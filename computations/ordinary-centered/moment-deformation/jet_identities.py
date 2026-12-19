"""Exact tests of the tree relations and the transfer by a formal root."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

from layers import reduce_row


def row(total, j, m, last, l, gaps):
    """Independent count by assigning connected components to slots."""
    # The first side of each path has size one. The last tree has
    # color classes of sizes l and last+1-l.
    colors = [(1, 2)]*m + [(l, last+1-l)]
    out = defaultdict(int)
    for flips in product((0, 1), repeat=len(colors)):
        i = sum(z[b] for z, b in zip(colors, flips))
        h = sum(z[1-b] for z, b in zip(colors, flips))
        sign = (-1)**(last*flips[-1])
        for gap in gaps:
            r = (total+gap)//2
            s = total-r
            # Use ordered pairs also for zero gap, a column rescaling.
            ways = comb(total-2*j, r-j)
            out[(gap,)] += sign*ways*factorial(r-j+i-1)*factorial(s-j+h-1)
    return {g: c for g, c in out.items() if c}


def forests(limit):
    count = paths = 0
    for a in range(3, limit+1):
        for u in range(a-1):
            for v in range(u, a-1-u):
                g = v-u
                total = 2*a-u-v
                c = total-a
                for j in range(g+1, a-v+1):
                    if j > c and 2*(u+v) >= a:
                        continue
                    if not g and j % 2:
                        continue
                    m = max(j-c, 0)
                    last = j-2*m
                    gaps = [z for z in range(total % 2, g+1, 2) if z or j % 2 == 0]
                    assert last > g and total-j+m+1 > a
                    pivots = {}
                    for l in range(1, last+1):
                        new = row(total, j, m, last, l, gaps)
                        col, w = reduce_row(new, pivots)
                        if w:
                            pivots[col] = w
                    assert len(pivots) == len(gaps), (a, u, v, j, gaps)
                    count += 1
                    paths += m > 0
    print('pair interpolation, a through', limit, 'matrices', count, 'with paths', paths)


def formal(a, k, emax):
    # Work in Q[t,u]/(t^a,u^(emax+1)). Divide each letter series by t.
    # The u-degree records total excess, including a cubic input with u^2.
    def add(*polys):
        z = defaultdict(int)
        for p in polys:
            for i, c in p.items():
                z[i] += c
        return {i: c for i, c in z.items() if c}

    def scale(p, u):
        return {i: c*u for i, c in p.items()}

    def mul(p, q):
        z = defaultdict(int)
        for (t, i), x in p.items():
            for (w, j), y in q.items():
                if t+w < a and i+j <= emax:
                    z[t+w, i+j] += x*y
        return {i: c for i, c in z.items() if c}

    def inverse(p):
        assert p[0, 0] == 1
        z = {}
        for i in range(emax+1):
            for t in range(a):
                z[t, i] = int(t == i == 0)-sum(
                    c*z.get((t-w, i-j), 0) for (w, j), c in p.items()
                    if (w or j) and w <= t and j <= i)
        return z

    one = {(0, 0): 1}
    x = {(i, 0): 1+i % 4 for i in range(a-1)}
    y = {(i, 0): (-1)**i*(i+2) for i in range(a-1)}
    g = mul({(0, 1): 1}, mul(y, add(x, y)))
    h = mul({(0, 2): 1}, mul(x, mul(y, y)))

    # Iteration of H = X + uG_2/H + u^2 G_3/H^2 without Lagrange inversion.
    root = x
    for _ in range(emax+1):
        inv = inverse(root)
        new = add(x, mul(g, inv), mul(h, mul(inv, inv)))
        if new == root:
            break
        root = new
    else:
        raise AssertionError("root iteration failed to stabilize")
    powers = [one]
    for _ in range(k*a):
        powers.append(mul(powers[-1], root))

    # Logarithmic derivative of 1-Xz-uG_2 z^2-u^2G_3 z^3.
    terms = {1: x, 2: g, 3: h}
    logarithm = {}
    B = {}
    N = {}
    count = 0
    for r in range(1, a+1):
        logarithm[r] = add(scale(terms.get(r, {}), r),
                           *(mul(z, logarithm[r-j]) for j, z in terms.items() if j < r))
        for e in range(emax+1):
            for t in range(a):
                value = powers[r].get((t, e), 0)
                assert logarithm[r].get((t, e), 0) == (value if e < r else 0)
                count += 1
            val = Q(a, r)*powers[r].get((a-r, e), 0)
            B[a-r, e] = val
            if e >= r:
                N[a-r, e] = val
    assert N and any(N.values())
    Bpowers = [one]
    Npowers = [one]
    truncated = add(B, scale(N, -1))
    left = one
    for q in range(1, k+1):
        left = mul(left, truncated)
        Npowers.append(mul(Npowers[-1], N))
        # Equation (12) checked before any omitted terms are removed.
        direct = mul(Bpowers[-1], B)
        formula = {}
        for s in range(a):
            d = q*a-s
            for e in range(emax+1):
                value = Q(q*a, d)*powers[d].get((s, e), 0)
                assert direct.get((s, e), 0) == value
                if value:
                    formula[s, e] = value
                count += 1
        Bpowers.append(formula)
    # Keep the terms with one or more omitted slots in the expansion.
    rhs = add(*(scale(mul(Npowers[i], Bpowers[k-i]), (-1)**i*comb(k, i))
                for i in range(k+1)))
    assert left == rhs
    # Count instances where the correction matters even though the list
    # length exceeds a+1. Use all deficits, including the last one.
    affected = sum(left.get((s, e), 0) != Bpowers[k].get((s, e), 0)
                   for s in range(a) for e in range(emax+1) if k*a-s-e > a+1)
    assert affected
    print('a k excess-limit', a, k, emax, 'coefficients', count, 'corrected entries', affected)


if __name__ == '__main__':
    forests(18)
    for args in [(3, 4, 5), (4, 5, 7), (5, 6, 10), (8, 8, 12), (11, 12, 14)]:
        formal(*args)
