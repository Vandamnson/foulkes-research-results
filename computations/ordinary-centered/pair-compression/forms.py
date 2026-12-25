"""Cubic eigenspaces in five variables and degree residues at s=d-2."""
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd

bounds = {(4, 1): 24, (3, 2): 19, (3, 1, 1): 18, (2, 2, 1): 18,
          (2, 1, 1, 1): 16, (1, 1, 1, 1, 1): 10}


def eigenspaces():
    triples = list(combinations_with_replacement(range(5), 3))
    assert len(triples) == 35
    top = Counter()
    seen = Counter()
    for n in range(2, 25):
        # Scalar-normalize one eigenvalue to one. Include repeated classes.
        for rest in combinations_with_replacement(range(n), 4):
            if not any(rest):
                continue
            a = (0,)+rest
            mult = tuple(sorted(Counter(a).values(), reverse=True))
            dims = Counter((a[i]+a[j]+a[k]) % n for i, j, k in triples)
            assert max(dims.values()) <= bounds[mult]
            top[mult] = max(top[mult], max(dims.values()))
            seen[mult] += 1
    assert sum(seen.values()) == 98256
    for mult, bound in bounds.items():
        clas = 25-sum(x*x for x in mult)
        assert 35-bound > clas and seen[mult]
        print("multiplicities", mult, "class", clas, "bound", bound,
              "largest seen", top[mult], "spectra", seen[mult])


def residues():
    fixed = 0
    for d in range(5, 81):
        s = d-2
        u = gcd(d, s)
        for e in range(d):
            valid = [x for x in range(d) if (e+s*x) % d == 0]
            assert len(valid) == (u if e % u == 0 else 0)
            if valid:
                assert all((x-valid[0]) % (d//u) == 0 for x in valid)
                fixed += 1
    print("central congruences through d=80", fixed)
    trials = 0
    for d in (40, 41, 60, 64, 65, 128, 512):
        s = d-2
        assert s >= 2+5*(d-1).bit_length()
        for D in (1, 2*d, 10**12):
            for i in range(s):
                # Generate compatible counts starting at the least c0 of residue i.
                c0 = D+(i-D) % s
                eta = [i+s*((D-i)//s) if j % 2 else i for j in range(d)]
                if max(eta) > D:
                    continue
                n = (101*(D+d*(d+2))+d-1)//d
                M = c0+s*n
                extras = [(c0-x)//s for x in eta]
                t = d*n+sum(extras)
                assert s*t+sum(eta) == d*M
                assert 0 <= min(extras) <= max(extras) <= n
                assert 9*t <= 10*d*n and 10*d*(n+max(extras)) <= 11*t
                trials += 1
    print("binary tests and compatible extra counts", trials)


if __name__ == "__main__":
    eigenspaces()
    residues()
