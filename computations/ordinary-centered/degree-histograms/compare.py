"""Check (7) to (10) by cycle averages, orbit counts and Kostka inversion."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import (centered, decompose, interlace, normal, orbits,
                        partitions, plethysm)


@cache
def weights(s, nu, L, cap, positive):
    """Restrict to fixed scalar grade, leaving all other letters as a GL type."""
    def value(w):
        v = orbits(normal((s,)+w), 1, cap)
        if positive:
            return v[L] if L < len(v) else 0
        return sum(v[:L+1])
    return decompose(list(partitions(sum(nu), len(nu))), value)[nu]


@cache
def transverse(d, height, L, cap):
    def value(w):
        v = orbits(w, 1, cap)
        return v[L] if L < len(v) else 0
    return decompose(list(partitions(d, height)), value)


def check(a, stop, height):
    n, L = a+1, a-1
    assert a*n >= 2*stop
    levels = [list(partitions(d, height)) for d in range(stop+1)]
    source, target = [plethysm(j, f, levels) for j, f in [(a, n), (n, a)]]
    ct = Counter()
    example = None
    for level in levels:
        for mu in level:
            if len(mu) < 2 or mu[0] < n:
                continue
            m, nu = mu[0], mu[1:]
            D = centered(n, mu)-centered(a, mu)
            Z = sum(centered(a, x) for x in interlace(mu) if sum(mu)-sum(x) >= n)
            up = sum(weights(s, nu, L, s+sum(nu), False) for s in range(m-n+1))
            assert target[mu]-source[mu] >= D-Z and up >= Z >= 0
            ct['labels'] += 1
            ct['D_below_Z'] += D < Z
            ct['D_above_positive_Z'] += D > Z > 0
            pair_sum = 0
            for B in range(4, m+1, 2):
                cap, s0 = B//2-1, m-B
                d = sum(mu)-B
                U = weights(s0, nu, L, d, True)
                inside = weights(s0, nu, L, cap, True)
                module = transverse(d, height, L, cap)
                pair = sum(module.get(chi, 0) for chi in interlace(mu) if sum(chi) == d)
                err = sum(weights(s0+sum(nu)-sum(rho), rho, L, cap, True)
                          for rho in interlace(nu) if sum(nu)-sum(rho) > B)
                assert D >= pair >= 0 and U >= inside >= pair >= inside-err
                pair_sum += pair
                ct['pairs'] += 1
                ct['positive_pair'] += pair > 0
                ct['Pieri_loss'] += inside > pair
                ct['site_loss'] += U > inside
                if pair > up > 0 and source[mu] > 0:
                    ct['single_B_strict'] += 1
                    example = (a,n,mu,B,source[mu],target[mu],D,Z,up,U,inside,pair)
            assert D >= pair_sum
    print("Parameters",a,stop,height,dict(sorted(ct.items())))
    if example:
        print("a b lower B S T D Z upper U inside pair",*example)
    return ct


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    total = Counter()
    for params in [(5,15,4), (6,21,3), (7,26,3), (8,34,2), (10,48,2)]:
        total.update(check(*params))
    print("Total", dict(sorted(total.items())))
    assert total["D_below_Z"] and total["positive_pair"]
