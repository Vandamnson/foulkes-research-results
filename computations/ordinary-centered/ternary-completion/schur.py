"""Check replacement of marked characters and insertion of a new deficit row."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"common-roots"))
from full import classes, chi, parts
assert __debug__


def join(a, b):
    return tuple(sorted(a+b, reverse=True))


def multiply(A, B):
    C = Counter()
    for (p, h), x in A.items():
        for (q, i), y in B.items():
            C[join(p, q), join(h, i)] += x*y
    return {k:w for k,w in C.items() if w}


def tensor(p, h):
    return {((1,)*p, (1,)*h): F(1)}


@cache
def site(p, h, l, exterior=True):
    ans = Counter()
    for rho, z in classes(l):
        vals = tensor(0, 0)
        for k in rho:
            atom = {(tuple(k*i for i in r), tuple(k*j for j in s)):F(1, u*v)
                    for (r,u),(s,v) in product(classes(p), classes(h))}
            vals = multiply(vals, atom)
        sign = (-1)**(l-len(rho)) if exterior else 1
        for key, a in vals.items():
            ans[key] += a*sign/z
    return {k:w for k,w in ans.items() if w}


def expand(V, p, h):
    ans = Counter()
    for gamma, mu in product(parts(p), parts(h)):
        a = sum(chi(gamma, u)*chi(mu, v)*w for (u,v),w in V.items())
        assert a >= 0 and int(a) == a
        ans[gamma, mu] = int(a)
    return ans


def main():
    # Each old pair represents its degree vector and full character.
    # The fourth one includes two occupied sites at one exponent pair.
    old = [(0,0,tensor(0,0)), (2,0,site(1,0,2)), (1,1,site(1,1,1)),
           (2,2,site(1,1,2)), (0,2,site(0,1,2)),
           (2,1,multiply(site(1,0,2), site(0,1,1)))]
    omitted = []
    for p, h, l in product(range(4), range(4), range(1,4)):
        if p+h == 0 or (p+h)*l > 5:
            continue
        omitted.append((p*l,h*l,site(p,h,l)))
        if not h:
            omitted.append((p*l,0,site(p,0,l,False)))
    omitted += [(2,2,multiply(site(1,1,1), site(1,1,1))),
                (1,2,multiply(site(0,1,1), site(1,1,1))),
                (3,1,multiply(site(1,1,1), site(1,0,2)))]
    stats = Counter()
    for (p,h,A),(q,i,B) in product(old, omitted):
        if p+q+h+i > 7:
            continue
        u, v = p+q, h+i
        raw = expand(multiply(A, B), u, v)
        rebuilt = expand(multiply(A, tensor(q,i)), u, v)
        stats["profile comparisons"] += 1
        extended = expand(multiply(A, tensor(q,i+3)), u, v+3) if v <= 4 else None
        for (gam, mu), value in raw.items():
            a = rebuilt[gam, mu]
            assert a >= value
            stats["multiplicities"] += 1
            stats["strict with nonzero original"] += a > value > 0
            stats["both colors positive"] += bool(gam and mu and value)
            if extended is not None and max(mu, default=0) <= 3:
                b = extended[gam, (3,)+mu]
                assert b >= a
                stats["branch comparisons"] += 1
                stats["strict branch with nonzero original"] += b > a > 0
    for k, v in sorted(stats.items()):
        print(k, v)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
