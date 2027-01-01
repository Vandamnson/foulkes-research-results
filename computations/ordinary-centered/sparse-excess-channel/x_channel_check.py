#!/usr/bin/env python3
"""Finite monomial tests of XChannelSharp.md, including g>1 and Poisson tags.

The thresholds and probabilities are chosen independently to exercise
the various branches. The examples do not estimate the asymptotic onset.
Only the Python standard library is needed.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations
from math import ceil, cos, exp, expm1, pi, sqrt

counts = Counter()
bounds = defaultdict(float)


def track(name, value, limit):
    counts[name] += 1
    bounds[name] = max(bounds[name], value)
    assert value < limit, (name, value, limit)


def phases(left, right, total):
    # Conjugate-oriented phases with the indicated real sum.
    x = (total * total + (left - right) * (left + right)) / (2 * total)
    y = sqrt(left * left - x * x)
    return complex(x, y) / left, complex(total - x, -y) / right


@lru_cache(None)
def unit_phase(growth, t, sign):
    if t == 0:
        return 1.
    step = phases(sqrt(t + growth), sqrt(t + growth + 2), 2 * sqrt(t))
    return unit_phase(growth, t - 1, sign) * step[sign]


class Channel:
    def __init__(self, h, g, factor):
        self.h = h
        self.g = g
        self.delta = 10000 * (g + h)
        self.T = factor * self.delta
        self.p = .006 / self.T
        self.P = self.p / h
        diff = .001 if g > 1 else 0.
        self.delta_g = -(g - 1) * diff
        self.phi = [sqrt((1 + diff) / g)] * (g - 1)
        self.phi.append(sqrt((1 + self.delta_g) / g))


    @lru_cache(None)
    def law(self, i, n):
        offset = 1000 * (i + 1) + 100
        mass = self.p * n
        cosine = cos(min(1., max(0., n / self.T - 1)) * pi / 2) ** 2
        if n >= 2 * self.T:
            cosine = 0.
        weights = {1: cosine * mass}
        if n > self.T:
            lam = mass / self.delta
            for _ in range(30):
                lam = (mass + offset * expm1(-lam)) / self.delta
            q = exp(-lam)
            for k in range(1, ceil(lam + 15 * sqrt(1 + lam)) + 30):
                q *= lam / k
                b = self.delta * k + offset
                if 2 * (b + 8) <= n:
                    weights[b - 8] = weights[b + 8] = q * (1 - cosine) / 2
        weights = {k: v for k, v in weights.items() if v > 1e-70}
        weights[0] = max(0., 1 - sum(weights.values()))
        mean = sum(k * v for k, v in weights.items())
        second = sum(k * k * v for k, v in weights.items())
        track('mean_relative', abs(mean - mass) / max(mass, 1e-15), 1e-10)
        track('second_moment_ratio', second / (1e-15 + mass**2 + self.delta * mass), 2)
        return weights

    def overlap(self, i, n):
        if n:
            previous = self.law(i, n - 1)
            value = sum(sqrt(p * previous.get(b, 0.) * (1 - b / n))
                        for b, p in self.law(i, n).items())
            track('law_overlap_scaled', abs(value - (1 - self.p / 2))
                  / (self.delta * self.p / self.T), 10)


    def vector(self, x, t, s):
        # normalized output indexed by all X, y, then new z_i occupations
        h, g = self.h, self.g
        z = (0,) * (g - 1)
        no = sum(self.law(i, n)[0] for i, n in enumerate(x)) / h
        out = {}
        if s == 1:
            for j, p in enumerate(self.phi):
                out[x + (t,) + tuple(g * int(k == j) for k in range(g))] = p * sqrt(no)
        else:
            out[x + (t,) + z + (g - 1 + s,)] = sqrt(no)
        for i, n in enumerate(x):
            base = 1000 * i + 9 + 4 * (0, 1, 4).index(s)
            for b, prob in self.law(i, n).items():
                if not b:
                    continue
                new_x = x[:i] + (n - b,) + x[i + 1:]
                if b == 1:
                    for sign in (0, 1):
                        q = base + 2 * sign
                        w = new_x + (t + q - s - 1,) + z + (g - 1 + q,)
                        out[w] = sqrt(prob / (2 * h)) * unit_phase(base - s - 1, t, sign)
                else:
                    v = 1.
                    if s == 1:
                        sign = int(b % 1000 == 108)
                        middle = b + (8 if not sign else -8)
                        v = phases(sqrt(g + middle - 8), sqrt(g + middle + 8),
                                   2 * sqrt(1 + self.delta_g))[sign]
                    out[new_x + (t,) + z + (g - 1 + s + b,)] = sqrt(prob / h) * v


        track('norm', abs(sum(abs(v) ** 2 for v in out.values()) - 1), 1e-12)
        for w in out:
            q = sum(w[h + 1:]) - g + 1
            assert not 30 <= q % 1000 <= 90
            assert sum(w[:h]) - w[h] + q == sum(x) - t + s
        return out

    def test(self, x):
        h, g = self.h, self.g
        for i, n in enumerate(x):
            self.overlap(i, n)
        vecs = {}
        inv = {}

        def add(x0, t, s):
            if min(x0) < 0 or (x0, t, s) in vecs:
                return
            key = (x0, t, s)
            vecs[key] = row = self.vector(*key)
            for word, value in row.items():
                assert word not in inv
                inv[word] = key, value.conjugate()

        def moved(i, j=None):
            return tuple(n - (k == i) + (k == j) for k, n in enumerate(x))

        def check(key, decrease, increase, target, name, coefficient=0., scale=1.):
            output = defaultdict(complex)
            for word, u in vecs[key].items():
                w = list(word)
                if decrease is not None:
                    if not w[decrease]:
                        continue
                    u *= sqrt(w[decrease])
                    w[decrease] -= 1
                if increase is not None:
                    w[increase] += 1
                    u *= sqrt(w[increase])
                hit = inv.get(tuple(w))
                if hit:
                    v, a = hit
                    output[v] += a * u


            if target is not None:
                assert target in vecs
                v = output.pop(target, 0.)
                if name == 'y_derivative':
                    track(name, abs(v - coefficient), 2e-11)
                else:
                    track(name, abs(v - coefficient) / scale, 15.)
            assert not output or max(map(abs, output.values())) < 2e-11
            counts['unwanted_transition_tests'] += 1

        for s in (0, 1, 4):
            for t in (0, 1, 5):
                add(x, t, s)
                add(x, max(t - 1, 0), s)
                for i in range(h):
                    add(moved(i), t, s)
                for i, j in permutations(range(h), 2):
                    add(moved(i, j), t, s)

        for s in (0, 1, 4):
            for t in (0, 1, 5):
                key = x, t, s
                check(key, h, None, (x, t - 1, s) if t else None,
                      'y_derivative', sqrt(t))
                for i, n in enumerate(x):
                    if not n:
                        continue
                    check(key, i, None, (moved(i), t, s), 'x_derivative_scaled',
                          sqrt(n) * (1 - self.P / 2), sqrt(n) * self.delta * self.P / self.T)
                    for j in range(h):
                        if j == i:
                            continue
                        term = sqrt(n * (x[j] + 1))
                        check(key, i, j, (moved(i, j), t, s), 'x_root_scaled',
                              term * (1 - self.P), term * self.delta * self.P / self.T)


                for j in range(h + 1, h + g + 1):
                    active = s == 0 and j == h + g
                    check(key, None, j, (x, t, 1) if active else None,
                          'z_creation_scaled', sqrt(1 + self.delta_g), self.p * self.T)
                    for i, n in enumerate(x):
                        if n:
                            check(key, i, j, (moved(i), t, 1) if active else None,
                                  'z_root_scaled', sqrt(n * (1 + self.delta_g)),
                                  sqrt(n) * self.p * self.T)
                    for k in range(h + 1, h + g + 1):
                        if k != j:
                            check(key, j, k, None, 'offdiag_z')

    def run(self):
        T = self.T
        levels = [0, 1, 2, T // 2, T, T + 1, 11 * T // 10, 3 * T // 2,
                  2 * T - 1, 2 * T, 3 * T, 20 * T]
        levels.extend(int(y * self.delta / self.p) for y in (.1, 1., 5., 16.))
        for k in range(len(levels)):
            self.test(tuple(levels[(k + 3 * i) % len(levels)] for i in range(self.h)))


if __name__ == '__main__':
    for h, g in ((1, 1), (2, 1), (2, 3), (3, 6)):
        for factor in (12, 50):
            Channel(h, g, factor).run()
    for name, count in sorted(counts.items()):
        print(f'{name}: {count}' + (f' max {bounds[name]:.6g}' if name in bounds else ''))
