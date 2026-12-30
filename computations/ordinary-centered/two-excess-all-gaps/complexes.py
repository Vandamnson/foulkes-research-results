"""Exercise the capped cohomology lemma over two and three letters."""
from functools import cache
from itertools import combinations, permutations
from math import isqrt

prime = 1000003
assert all(prime % d for d in range(2, isqrt(prime)+1))


def comps(d, rank):
    if rank == 1:
        yield (d,)
    else:
        for i in range(d+1):
            for tail in comps(d-i, rank-1):
                yield (i,)+tail


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def inc(x, i, d=1):
    return tuple(a+(d if t == i else 0) for t, a in enumerate(x))


def sign(x):
    return (-1)**sum(y > z for i, y in enumerate(x) for z in x[i+1:])


def rank_columns(columns):
    pivots = {}
    for col in columns:
        u = {key: value % prime for key, value in col.items() if value % prime}
        while u:
            key = min(u)
            if key not in pivots:
                inv = pow(u[key], -1, prime)
                pivots[key] = {k: t*inv % prime for k, t in u.items()}
                break
            m = u[key]
            for k, t in pivots[key].items():
                a = (u.get(k, 0)-m*t) % prime
                if a:
                    u[k] = a
                elif k in u:
                    del u[k]
    return len(pivots)


def check(v, cap, alt, eta):
    """At a highest type compute upper bounds on all spaces of cocycles."""
    r = len(eta)
    assert (v-r+1)*cap >= sum(eta)+eta[0]
    gens = [w for d in range(2, cap+1) for w in comps(d, r)]

    @cache
    def rows(start, m, weight):
        if min(weight) < 0 or sum(weight) < 2*m or sum(weight) > cap*m:
            return ()
        if m == 0:
            return ((),)
        return tuple((gens[u],)+tail for u in range(start, len(gens))
                     for tail in rows(u+int(alt), m-1, sub(weight, gens[u])))

    def basis(p, weight):
        for wedge in combinations(range(r), p):
            left = sub(weight, tuple(int(i in wedge) for i in range(r)))
            for slots in rows(0, v, left):
                yield slots, wedge

    def column(state):
        slots, wedge = state
        out = {}

        def add(label, s, t, value):
            if (alt and len(set(s)) < len(s)) or len(set(t)) < len(t):
                return
            key = (label, tuple(sorted(s)), tuple(sorted(t)))
            out[key] = out.get(key, 0)+value*sign(t)*(sign(s) if alt else 1)
        for u, w in enumerate(slots):
            for j, a in enumerate(w):
                if a == 0:
                    continue
                cut = inc(w, j, -1)
                if sum(w) > 2:
                    add(-1, slots[:u]+(cut,)+slots[u+1:], (j,)+wedge, a)
                if j:
                    add(j, slots[:u]+(inc(cut, j-1),)+slots[u+1:], wedge, a)
        for u, j in enumerate(wedge):
            if j:
                add(j, slots, wedge[:u]+(j-1,)+wedge[u+1:], 1)
        return out

    spaces, cycles, lengths = [], [], []
    for p in range(r+1):
        n = sum(sign(pi)*sum(1 for _ in basis(
                    p, tuple(x+pi[i]-i for i, x in enumerate(eta))))
                for pi in permutations(range(r)))
        assert n >= 0
        spaces.append(n)
        bs = tuple(basis(p, eta))
        lengths.append(len(bs))
        cycles.append(len(bs)-rank_columns(column(w) for w in bs))
    # True highest cocycle multiplicities are <= cycles, by reduction.
    # Their sums in consecutive degrees are >= spaces[p-1] since D^2=0.
    assert all(cycles[p]+cycles[p-1] == spaces[p-1] for p in range(1, r+1)), (v, cap, alt, eta, spaces, cycles, lengths)
    assert spaces[-1] == cycles[-1]
    rows.cache_clear()
    return spaces, cycles, lengths


def main():
    matrix = nonzero = total = maximum = rev = 0
    for alt in (False, True):
        for r, v, cap in [(2, 4, 5), (2, 5, 6), (2, 6, 5), (3, 4, 7), (3, 5, 6)]:
            weight = min(2*v+3, 15)
            for d in range(2*v+1, weight+1):
                for eta in comps(d, r):
                    if tuple(sorted(eta, reverse=True)) != eta or eta[-1] == 0:
                        continue
                    if d+eta[0] > (v-r+1)*cap:
                        continue
                    spaces, cycles, sizes = check(v, cap, alt, eta)
                    matrix += r+1
                    total += sum(sizes)
                    maximum = max(maximum, *sizes)
                    nonzero += int(sum(spaces[1:]) > 0)
                    rev += int(alt and sum(spaces[1:]) > 0)
    assert rev > 0 and nonzero > rev
    print('positive cochain degrees present at', nonzero, 'types, alternating', rev)
    print('matrices', matrix, 'weight columns', total, 'maximum', maximum)
    print('Exact highest-weight equalities certify vanishing on the samples.')


if __name__ == '__main__':
    assert __debug__
    main()
