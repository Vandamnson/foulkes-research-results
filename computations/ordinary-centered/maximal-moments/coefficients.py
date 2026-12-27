"""Compare selected rows with the signed partition expansion over Q."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from math import comb, factorial as fac, perm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'growing-order'))
import formal

assert __debug__


def profiles(n, lower=1):
    if not n:
        yield ()
    for j in range(lower, n+1):
        for tail in profiles(n-j, j):
            yield (j,)+tail


def word(pairs):
    return tuple(sorted(((0,)*k, 0, h) for k, h in pairs))


def rows(p):
    r = sum(p)
    z = p.count(1)
    ds = p[z:]
    J = len(ds)
    if not J:
        yield 1, word([(2, 0)] + [(1, 1)]*(z-2)), 0
    elif z:
        yield 0, word([(J+1, 0)] + [(d-1, d) for d in ds] + [(1, 1)]*(z-1)), 0
    elif J == 1:
        yield 0, word([(r, 0)] + [(0, 1)]*(r-1)), 0
    else:
        for d0 in sorted(set(ds)-{2}):
            rest = list(ds)
            rest.remove(d0)
            yield 0, word([(J, 0), (d0-1, d0-1)] + [(d-1, d) for d in rest]), d0


def losses(ds, m, a):
    return sum(Q(prod(comb(d, e) for d, e in zip(ds, es)), comb(a, sum(es)))
               for es in product(*(range(d+1) for d in ds)) if es[0] >= m)


def predict(p, d0, a):
    r = sum(p)
    alpha = Q(a-r+2, 2*(a-r+1))
    z = p.count(1)
    ds = list(p[z:])
    J = len(ds)
    if not J:
        return -alpha*r*(r-1)
    if z:
        return Q(2*(-1)**J*z*prod(ds), fac(J+2))*losses(ds, 0, a)
    if J == 1:
        return Q(-2*r, perm(a, r))*(a-2+Q(r, 2)-alpha*(r-1))
    ds.remove(d0)
    scale = 2*(1+ds.count(d0))*prod(ds)
    ds.insert(0, d0)
    coeff = Q((-1)**(J+1)*d0, fac(J+1))*losses(ds, 1, a)
    s = d0-1
    if s in (J-1, J):
        extra = (alpha*(s+1)-1)*losses(ds, d0, a)/fac(s+1)
        extra *= d0 if s == J else 1
        assert abs(extra) < abs(coeff)
        coeff += extra
    ratio = losses(ds, d0, a)/losses(ds, 1, a)
    assert ratio == Q(1, comb(a-r+d0, d0-1))
    return scale*coeff


def matrix(r):
    ps = list(profiles(r))
    records = {}
    for p in ps:
        table = defaultdict(int)
        for *key, factor in formal.choices(word_as_input(p), 0):
            table[tuple(key)] += factor
        records[p] = table
    for a in (2*r+1, 3*r+2, 7*r+4):
        expansion = {p: formal.expand(t, r, a)[0] for p, t in records.items()}
        checks = 0
        for p in ps:
            J = len(p)-p.count(1)
            for power, row, d0 in rows(p):
                target = predict(p, d0, a)
                assert target
                for q in ps:
                    K = len(q)-q.count(1)
                    if K > J or (K == J and not p.count(1) and q.count(1)):
                        continue
                    c = expansion[q][power, row]
                    assert c == (target if p == q else 0), (p, q, a, row, c, target)
                    checks += 1
        print('full expansions', r, 'width', a, 'columns', len(ps), 'entries', checks)


def word_as_input(p):
    return tuple(((0,)*d, (), d) for d in p)


def selected(p, requests, a):
    """Only J+1 surviving vector factors apart from first moments.
    Keep all receiver terms until the final sum. No binomial cancellation
    or restrictions on the imbalance of the receiver are imposed.
    """
    z = p.count(1)
    ds = p[z:]
    J = len(ds)
    r = sum(p)
    alpha = Q(a-r+2, 2*(a-r+1))
    sums = defaultdict(Q)
    for order in (1, 2):
        for k in range(min(order, z)+1):
            g = order-k
            for bits in product((0, 1), repeat=J):
                s = sum(bits)
                if s+k == 0:
                    continue
                donors = [j for j in range(J) if bits[j]]
                factor = (comb(order, k)*perm(z, k)*prod(ds[j] for j in donors)
                          * (1 if order == 1 else -alpha))
                for target in requests:
                    for pos in set(target):
                        x, _, w = pos
                        if len(x) != s+k:
                            continue
                        rest = list(target)
                        rest.remove(pos)
                        if rest.count(((0,), 0, 1)) != z-k:
                            continue
                        rest = [node for node in rest if not formal.first(node)]
                        if len(rest) != J:
                            continue
                        for final in set(permutations(rest)):
                            if any(len(x) != d-bit for (x, _, h), d, bit
                                   in zip(final, ds, bits)):
                                continue
                            # In a scalar row, the number of vector letters fixes
                            # the slot sizes. Distinct assignments are counted once.
                            for es in product(*(range(d+1) for d in ds)):
                                e = sum(es)
                                if e < g:
                                    continue
                                b = [node[2]-d+loss for node, d, loss in zip(final, ds, es)]
                                if any(h < 0 or (not moved and h)
                                       for h, moved in zip(b, bits)):
                                    continue
                                mult = (prod(comb(d, h) for d, h in zip(ds, es))
                                        * perm(e, g))
                                for c in range(e-g+1):
                                    v = e-g-c
                                    q = s+v
                                    if 2+q < e or w < c+order-1:
                                        continue
                                    assert w-c-order+1+sum(b) == v
                                    # v! orders of the additional labels within
                                    # their cycles, with the cycle sizes fixed.
                                    count = mult*comb(e-g, c)*fac(v)
                                    sign = (-1)**(q+v+c+g)
                                    sums[target] += factor*Q(sign*2*count,
                                                            perm(a, e)*fac(2+q-e))
    return sums


def larger(r):
    a = 2*r+1
    checks = 0
    seen = set()
    ps = list(profiles(r))
    for p in ps:
        J = len(p)-p.count(1)
        if J < 1:
            continue
        targets = {}
        for q in ps:
            if len(q)-q.count(1) != J or (p.count(1) and not q.count(1)):
                continue
            if not q.count(1) and J == 1:
                continue
            for power, row, d0 in rows(q):
                assert not power and row not in targets
                targets[row] = (q, d0)
        values = selected(p, targets, a)
        for row, (q, d0) in targets.items():
            c = predict(q, d0, a) if p == q else 0
            assert c == values[row], (p, q, d0, c, values[row])
            if p == q and d0 in (J, J+1):
                seen.add((J, d0))
            checks += 1
    print('separate vector factors', r, 'entries', checks, 'exchanges', sorted(seen))


if __name__ == '__main__':
    matrix(3)
    matrix(5)
    larger(7)
    larger(9)
