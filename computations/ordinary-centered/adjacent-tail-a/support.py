"""Check the support restriction by Lie algebra equations on site polynomials."""
from collections import defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement

P = 1009
assert all(P % i for i in range(2, 32))


def rank(columns):
    reduced = {}
    for g in columns:
        f = dict(g)
        while f:
            lead = max(f)
            if lead not in reduced:
                inv = pow(f[lead], -1, P)
                reduced[lead] = {j: t*inv % P for j, t in f.items()}
                break
            a = f[lead]
            for j, t in reduced[lead].items():
                v = (f.get(j, 0)-a*t) % P
                if v:
                    f[j] = v
                else:
                    f.pop(j, None)
    return len(reduced)

assert __debug__


def parts(n, k):
    if k == 1:
        yield (n,)
        return
    for j in range(n+1):
        for rest in parts(n-j, k-1):
            yield (j,)+rest


def test(N, s, t):
    # Index 0 means x, and indices 1,...,t are the lower letters.
    stats = [0]*6
    for alt in (0, 1):
        @cache
        def norm(m):
            if not alt:
                return tuple(sorted(m)), 1
            if len(set(m)) != len(m):
                return (), 0
            inv = sum(a > b for i, a in enumerate(m) for b in m[i+1:])
            return tuple(sorted(m)), (-1)**inv

        def apply(m, i, j):
            for y, block in enumerate(m):
                if not block[j]:
                    continue
                a = list(block)
                a[i] += 1
                a[j] -= 1
                u, sign = norm(m[:y]+(tuple(a),)+m[y+1:])
                if sign:
                    yield u, sign*block[j]

        def equations(m):
            out = defaultdict(int)
            for i in range(1, t):
                for u, c in apply(m, i, i+1):
                    out[i, u] += c
            # Cross Casimir on the Cartan component has eigenvalue j*(mu_1+t).
            out[0, m] -= j*(mu[0]+t)
            for i in range(1, t+1):
                for u, c in apply(m, i, 0):
                    for v, d in apply(u, 0, i):
                        out[0, v] += c*d
            return {idx: a % P for idx, a in out.items() if a % P}

        groups = defaultdict(list)
        enum = combinations if alt else combinations_with_replacement
        sites = [(x,)+rest for x in (0, 1) for rest in parts(s-x, t)]
        for m in enum(sites, N):
            j, *tail = map(sum, zip(*m))
            if j >= 2 and tail == sorted(tail, reverse=True):
                groups[j, tuple(tail)].append(m)
        for (j, mu), basis in groups.items():
            d = mu[0]+j-mu[1]
            index = 0 if d > N else 3
            corank = len(basis)-rank(map(equations, basis))
            stats[index] += 1
            stats[index+1] += len(basis)
            stats[index+2] += corank
            assert d <= N or not corank, (N, s, t, alt, j, mu)
    print(N, s, t, *stats)


print("N s lower-rank forbidden-groups columns nullity other-groups columns nullity")
for args in [(3, 2, 3), (4, 3, 2), (4, 3, 3), (5, 2, 3),
             (5, 3, 3), (6, 3, 2), (6, 4, 2)]:
    test(*args)
