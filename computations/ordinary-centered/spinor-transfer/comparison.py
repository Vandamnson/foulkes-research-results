"""Ordinary characters split into occupied and correction contributions."""
from collections import Counter
import sys
from kernels import (add, clean, mul, hw, C, factor, common, positive, string)
from character import K, rows, pieces, eligible, coeff, partial
from generation import shuffles
sys.path.insert(0, "../even-gap-transfer")
from decomposition import parts


def comparison(a, b, nu, counts):
    q, m, p = nu[0], len(nu), sum(nu)
    if q == 2:
        l = nu.count(2)

        def split(n, c):
            return parts(n, c, m, l)
    else:
        assert eligible(nu) and len(list(shuffles(nu))) <= 1

        def split(n, c):
            return pieces(n, c, nu)

    target, source = dict(split(b, a)), dict(split(a, b))
    assert source.keys() <= target.keys()
    terms = []
    for s in sorted(target):
        g = clean(add(target[s], source.get(s, ()), -1))
        if s:
            terms.append((a+b-2*s if s <= a else 0, g))
            counts["occupied terms"] += 1
            continue
        z = ()
        if q == 2:
            if p <= a:
                t = mul(string(m-l+1), C(a, b, p))
                terms.append((a+b-2*p, t))
                z = t
                counts["two-column hooks"] += 1
        else:
            for r, beta, M, e in rows(nu, b):
                for H in range(max(a-M+1, r), min(a, b-M)+1):
                    W = a+b-M+1-H
                    E = a*b+beta+1-H*W
                    assert W > H and E >= 1
                    t = tuple(v*e for v in mul(string(E), C(H, W, r)))
                    terms.append((H+W-2*r, t))
                    z = add(z, t)
                    counts["shear correction terms"] += 1
        assert clean(z) == g, (a, b, nu)
    hlist = [D//2 for D, g in terms if D % 2]
    J = common(max(hlist), min(hlist)) if hlist else (1,)
    total = ()
    for D, f in terms:
        assert positive(mul(factor(D), f))
        assert positive(mul(J, f))
        total = add(total, f)
    delta = clean(add(K(b, a, nu), K(a, b, nu), -1))
    assert clean(total) == delta
    val = mul(delta, J)
    assert positive(val)
    counts["top two row differences"] += max(0, (a*b-p)//2-q+1)
    counts["weighted inequalities with positive value"] += len(hw(val))
    counts["distinct spin indices per comparison", len(set(hlist))] += 1
    counts["pairs with odd gap" if (b-a) % 2 else "pairs with even gap"] += 1


def main():
    family = [(2,)*l+(1,)*(m-l) for m in range(1, 8)
              for l in range(1, m+1)]
    family += [(3,)*v+(2,)*w+(1,)*f for v in range(1, 5) for w in range(5)
               for f in range(5) if 2 <= w+f <= 5 and v+w+f <= 7]
    family += [(4,)+(1,)*4, (4, 2, 1, 1, 1), (5, 2)+(1,)*5]
    counts = Counter()
    for a in range(3, 11):
        for b in range(a+1, a+6):
            for nu in family:
                if a >= len(nu)+2:
                    comparison(a, b, nu, counts)
        partial.cache_clear()
        coeff.cache_clear()
    for k, v in sorted(counts.items(), key=lambda u: str(u[0])):
        print(k, v)


if __name__ == "__main__":
    main()
