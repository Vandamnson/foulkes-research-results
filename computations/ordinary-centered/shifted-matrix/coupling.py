"""Small exact checks for (3), (19)'s dimension ratio and (20) in Proof.md.

The numerical comparison in (19) is only claimed at the large onset.
The transportation test checks the existence of the marginal coupling
on every small edge by an independent integer maximum-flow computation.
"""
from collections import Counter, deque
from functools import lru_cache
from itertools import permutations
from math import comb, prod
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "first-order-torus"))
from branching import compositions, partitions, mul, factor, power


def strips(k):
    return list(partitions(k, k)) if k else [()]


def reduced(a):
    return tuple(i for i in a if i)


def transpose(a):
    return tuple(sum(v > i for v in a) for i in range(max(a, default=0)))


def dominant(x):
    return all(a >= b for a, b in zip(x, x[1:]))


def drop(a):
    for i in range(len(a)):
        if i+1 == len(a) or a[i] > a[i+1]:
            yield reduced(a[:i] + (a[i]-1,) + a[i+1:])


def dim(a, n):
    a = tuple(a) + (0,)*(n-len(a))
    D = prod(Q(a[i]-a[j]+j-i, j-i)
             for i in range(n) for j in range(i+1, n))
    assert D.denominator == 1
    return D.numerator


@lru_cache(None)
def schur(a, alphabet):
    """Jacobi-Trudi on an alphabet of monomial weights."""
    n = len(alphabet[0])
    h = power(alphabet, False, sum(a))
    total = Counter()
    for perm in permutations(range(len(a))):
        row = [z-i+j for i, (z, j) in enumerate(zip(a, perm))]
        if min(row, default=0) < 0:
            continue
        parity = sum(x > y for i, x in enumerate(perm) for y in perm[i+1:])
        term = Counter({(0,)*n: (-1)**parity})
        for j in row:
            term = mul(term, h[j])
        total.update(term)
    assert min(total.values(), default=0) >= 0
    return +total


def irreducibles(char, n):
    delta = factor(n, [(i, j) for i in range(n) for j in range(i+1, n)])
    terms = mul(char, delta)
    out = {}
    for wt, v in terms.items():
        if v and dominant(wt):
            assert v > 0
            out[wt] = v*dim(wt, n)
    assert sum(out.values()) == sum(char.values())
    return out


def pieri(x, y, mode):
    if mode == -1:
        return all(u >= v for u, v in zip(x, y)) and sum(x)-sum(y) == 1
    return (sum(y)-sum(x) == mode and all(v >= u for u, v in zip(x, y))
            and all(u >= v for u, v in zip(x, y[1:])))


def transport(x, y, mode):
    """Compare normalized dimension masses on two constituent spectra."""
    sx, sy = sum(x.values()), sum(y.values())
    source, sink = "source", "sink"
    net = {source: {}, sink: {}}

    def edge(a, b, c):
        net.setdefault(a, {})[b] = c
        net.setdefault(b, {})[a] = 0

    for i, (wt, v) in enumerate(x.items()):
        edge(source, i, v*sy)
        for j, z in enumerate(y):
            if pieri(wt, z, mode):
                edge(i, -j-1, sx*sy)
    for j, v in enumerate(y.values()):
        edge(-j-1, sink, v*sx)
    total = 0
    while True:
        prev, queue = {source: None}, deque([source])
        while queue and sink not in prev:
            v = queue.popleft()
            for w, cap in net[v].items():
                if cap and w not in prev:
                    prev[w] = v
                    queue.append(w)
        if sink not in prev:
            break
        u, amount = sink, sx*sy
        while u != source:
            amount = min(amount, net[prev[u]][u])
            u = prev[u]
        total += amount
        u = sink
        while u != source:
            net[prev[u]][u] -= amount
            net[u][prev[u]] += amount
            u = prev[u]
    assert total == sx*sy


def run(s, z, b, ext, check_full):
    n = s+z
    y = tuple(compositions(1, z))
    dual = Counter({tuple(-j for j in u): 1 for u in compositions(1, s)})
    E = tuple(compositions(s-1, s))
    n1 = len(E)
    mix = [u for u in compositions(s, n) if sum(u[s:])]
    gt = [u for u in mix if sum(u[s:]) >= 2]
    # Bound the Z degree, since higher weights never lower total Z degree.
    MAX = min(b, n1-1)
    direct = power(mix, ext, MAX)
    gt = power(gt, ext, MAX)
    dz = factor(n, [(i, j) for i in range(s, n) for j in range(i+1, n)])
    uxz = Counter({a+d: 1 for a in dual for d in y})
    checks = Counter()

    def at_beta(a, beta):
        c = mul(a, dz)
        u = Counter({v[:s]: d for v, d in c.items() if v[s:] == beta and d})
        assert min(u.values(), default=0) >= 0
        return u

    if check_full:
        full = power(list(compositions(s, n)), ext, b)[b]
        total_weyl = factor(n, [(i, j) for i in range(n) for j in range(i+1, n)])
        actual = mul(full, total_weyl)
        head = power(list(compositions(s, s)), ext, b)
        head_weyl = factor(s, [(i, j) for i in range(s) for j in range(i+1, s)])

    for B in range(MAX+1):
        for beta in partitions(B, z):
            Y = [[Counter(), Counter()] for p in range(B+1)]
            for w in range(B+1):
                for nu in map(reduced, strips(w)):
                    nu_z = transpose(nu) if ext else nu
                    if len(nu_z) > z:
                        continue
                    D = dim(nu, n1)
                    if w:
                        rem = sum(dim(mu, n1) for mu in drop(nu))
                        assert rem*(n1-B) <= B*D
                        checks["ratios"] += 1
                    label = schur(nu, E)
                    assert sum(label.values()) == D
                    lowchar = schur(nu_z, y)
                    lowchar = Counter({(0,)*s+v: d for v, d in lowchar.items()})
                    for l in range((B-w)//2+1):
                        aux = at_beta(mul(lowchar, gt[l]), beta)
                        if not aux:
                            continue
                        plus = mul(label, aux)
                        Y[w+l][0].update(plus)
                        for mu in drop(nu):
                            mid = mul(schur(mu, E), aux)
                            minus = mul(dual, mid)
                            Y[w+l-1][1].update(minus)
                            a = irreducibles(mid, s)
                            left = irreducibles(minus, s)
                            right = irreducibles(plus, s)
                            transport(a, left, -1)
                            transport(a, right, s-1)
                            checks["couplings"] += 1
                            checks["mixed"] += int(len(a)>1 and len(left)>1 and len(right)>1)
            for p, (pos, neg) in enumerate(Y):
                assert pos == at_beta(direct[p], beta)
                assert neg == at_beta(mul(direct[p], uxz), beta)
                checks["characters"] += 2
            if check_full:
                seq = [Counter(), Counter()]
                for p, pair in enumerate(Y):
                    for i, el in enumerate(pair):
                        seq[i].update(mul(head[b-p], el))
                A, D = [mul(el, head_weyl) for el in seq]
                for tau in partitions(b*s-B, s):
                    if tau[-1] < beta[0]:
                        continue
                    target = actual[tau+beta]
                    assert A[tau] >= target >= A[tau]-D[tau]
                    checks["first differential"] += 1
                    checks["nonzero costs"] += int(D[tau]>0 and A[tau]>target)
    return checks


if __name__ == "__main__":
    counts = Counter()
    for s, z, b, full in [(2, 2, 3, True), (3, 2, 3, True), (3, 2, 4, True),
                          (3, 3, 3, True), (4, 1, 3, False)]:
        for ext in [False, True]:
            data = run(s, z, b, ext, full)
            print((s, z, b, ext), "edges", data["couplings"],
                  "characters", data["characters"])
            counts.update(data)
    for name in sorted(counts):
        print(name, counts[name])
