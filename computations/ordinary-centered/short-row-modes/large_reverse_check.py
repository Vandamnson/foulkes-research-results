"""Finite tests of the local list and degree operations in LargeReverse.md.

These test intermediate ledgers and projection tolerances at exact
integer scales, not the asymptotic theorem or its onset.
"""
from collections import Counter
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

rng = Random(482713)


def partition(values):
    return all(x >= y for x, y in zip(values, values[1:] + [0]))


def allocate(total, low, high):
    result = low[:]
    rest = total - sum(low)
    assert rest >= 0 and len(low) == len(high)
    order = list(range(len(low)))
    rng.shuffle(order)
    for i in order:
        assert high[i] >= low[i]
        use = min(high[i] - low[i], rest)
        result[i] += use
        rest -= use
    assert rest == 0
    return result


def ledgers():
    # L = T^100. Small ranks suffice for the local conditions here.
    count = cuts = prefixes = scrambled = 0
    direct = 0
    for e, d, n, p in product((40, 46), (2, 5, 16, 17, 21), (39, 42), (1, 3)):
        T = 10**e
        L, D, m, cap = T**100, T**68, T**38, T**80
        R = 100 * (n+d)
        f = p+1
        for scale in ((1, 3) if d>=17 else (10, 12)):
            a = (scale*L if d>=17 else L//scale) + d % 2
            a += (a+d) % 2
            b, c = a+1, a+d
            assert c % 2 == 0
            lo = [1] * n
            lo[0] = c
            # Several lower rows straddling the activation interval.
            for u, amount in enumerate((1, cap-1, 5*cap//4, 7*cap//4, 8*cap), 1):
                lo[-u] = amount

            upper = [c]*(n-5)+lo[-5:]
            beta = sorted(allocate(b*d+L, lo, upper), reverse=True)
            assert beta[0] == c and sum(beta) == b*d+L
            # Removing a horizontal strip reduces row i first by up to
            # beta_i-beta_{i+1}, from the largest column indices.
            star = beta[:]
            strip = f*(D+d)
            for i in range(n):
                x = min(strip, beta[i]-(beta[i+1] if i+1 < n else 0))
                star[i] -= x
                strip -= x
            assert not strip and partition(star)
            points = [2*cap]+[x for x in star if cap < x < 2*cap]+[cap]
            _, pos = max((x-y, x+y) for x, y in zip(points, points[1:]))
            h = sum(2*x > pos for x in star)
            ends = [j for j in range(1, h)
                    if 2*n*star[j] <= (2*n-1)*star[j-1]]+[h]
            start = 0
            qs = []
            for end in ends:
                q = star[start]//(T**5*d)*d
                assert star[end-1]-star[end] >= 4*q
                if qs:
                    assert (qs[-1]-q)*10*n >= qs[-1]
                assert q >= R**24 and q % d == 0
                qs += [q] * (end-start)
                start = end
                cuts += 1
            qs += [0]*(n-h)
            Lambda = [x-q for x, q in zip(star, qs)]
            assert partition(Lambda)
            for N in (0, a//2, a-a//(2*T**2)):
                for mass in (0, L//2, L-L//(2*T**2)):
                    if not N and mass:
                        continue
                    wu = L-f*D-mass

                    vmax = [x-(x+4*T**2-1)//(4*T**2) for x in star[:h]]
                    v = allocate(N*d+mass, [0]*h, vmax)+[0]*(n-h)
                    F = b-f-N-m-(sum(qs)//d if d>=17 else 0)
                    low = [(x+d*T**4-1)//(d*T**4) for x in star[:h]]
                    high = [(Lambda[i]-v[i])//d for i in range(h)]
                    add = allocate(F, low, high)+[0]*(n-h)
                    w = [x+d*y for x, y in zip(v, add)]
                    debt = [x-y for x, y in zip(Lambda, w)]
                    assert min(debt) >= 0
                    assert sum(debt) == wu+d*m-(sum(qs) if d<17 else 0)
                    for total in (wu, wu+d*m):
                        assert total//(n+p+d) > total//m+m+1
                    assert wu//m-m-1 > T**8
                    assert wu//m+m+1 < D

                    order = sorted(range(n), key=w.__getitem__, reverse=True)
                    scrambled += int(order != list(range(n)))
                    ws = [w[i] for i in order]
                    sig = ws[:]
                    for j in range(h//2):
                        s = sig[h-1-j]//T**8
                        sig[j] += s
                        sig[h-1-j] -= s
                    sig.sort(reverse=True)
                    assert sum(sig) == sum(ws)
                    assert all(abs(x-y)*T**8 <= 4*y for x, y in zip(sig,ws))
                    if d<17:
                        assert all(x<=y for x, y in zip(sig,star))
                        assert sum(star)-sum(sig) == wu+d*m
                        direct += 1
                        count += 1
                        continue
                    chi = sorted((sig[j]+debt[i] for j, i in enumerate(order)),
                                 reverse=True)
                    assert all(x >= y for x, y in zip(chi,sig))
                    assert sum(chi)-sum(sig) == wu+d*m
                    for x, y, q in zip(star, chi, qs):
                        assert abs(x-y-q)*R**22 <= q

                    current = chi
                    for end, start in reversed(list(zip(ends, [0]+ends))):
                        after = [x+qs[start] for x in chi[:start]] + star[start:]
                        if start:
                            after[0] += (sum(chi)-sum(after)) % d
                        assert partition(after) and after[end:] == current[end:]
                        inc = [x-y for x, y in zip(after[:end],current[:end])]
                        assert min(inc) > 0 and sum(inc) % d == 0
                        size = sum(inc)//d
                        ell = sum(inc)-min(inc)*end
                        assert size >= (R**16+n)*(1+ell)
                        current = after
                        prefixes += 1
                    assert current == star
                    count += 1
    print("Filler and sorting ledgers, scrambled orders", count, scrambled)
    print("Cuts and prefix corrections", cuts, prefixes)
    print("Direct corrections below degree 17", direct)


def codec():
    count = 0
    for t in range(2, 7):
        # g=1. Use one tagged old coordinate i=0 with positive power.
        atoms = [(x, t-x+u, u) for u in range(2) for x in range(1, t+u+1)]
        for group in combinations(atoms, 4):
            source = Counter({x: 1+i%3 for i, x in enumerate(group)})
            images = set()
            for up in combinations(group, 2):
                target = Counter()
                for (x, y, u), multiplicity in source.items():
                    s = 1 if (x,y,u) in up else -1
                    target[(1+s,x-s,y,u)] += 1
                    target[(1,x,y,u)] += multiplicity-1
                assert sum(z*m for (z,x,y,u),m in target.items()) == sum(source.values())
                decoded = Counter()
                for (z,x,y,u), m in target.items():
                    decoded[(x+z-1,y,u)] += m
                assert decoded == source

                images.add(tuple(sorted((atom, m) for atom, m in target.items() if m)))
                count += 1
            assert len(images) == 6
    print("List inversions with repetitions", count)


if __name__ == "__main__":
    ledgers()
    codec()
