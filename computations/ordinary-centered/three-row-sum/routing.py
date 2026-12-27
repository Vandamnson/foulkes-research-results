"""Pieri paths, including two equal large degrees and old paths at the same outputs."""
from collections import Counter
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'second-site'))
from routes import triples, strip, remove

assert __debug__


def label(p, x, k):
    s = max(1, x)
    if not p:
        t = k+1
    elif x < 2:
        t = 1+x if k == 0 else 2*k+2-x
    else:
        t = k+2
    return t, s


def check(i, j, mu):
    h, (m, w, v) = len(mu)+1, mu[:3]
    p, g, c = m+w-i-j, i-j, j-h
    assert g >= 1 and c >= 0 and p >= 0 and j >= v+p+2*c+5
    coding = {(label(p, x, k)): (x, k) for x in range(min(p, g)+1)
              for k in range(c+1)}
    assert len(coding) == (min(p, g)+1)*(c+1)
    used = set()
    counts = Counter()
    for x, chi, rho in triples(i, j, mu):
        assert strip(mu, chi, i) and strip(chi, rho, j+x)
        assert rho[0]+x <= v+p and chi[1] <= v+p
        for k in range(min(c, rho[0]-2, rho[0]-rho[1])+1):
            t, s = label(p, x, k)
            l = j-t
            b = min(g+t, max(0, w-l))
            gamma = (chi[0]+g+t-b, chi[1]+b)+chi[2:]
            sigma = (rho[0]+g+x+t,)+rho[1:]
            assert strip(mu, gamma, l) and strip(gamma, sigma, j)
            assert sigma[0] >= gamma[1]
            val = g-s
            out = l, gamma, sigma, val
            assert 0 <= val < g and out not in used
            used.add(out)
            a, r = coding[j-l, g-val]
            assert a == x and r == k
            b2 = min(i-l, max(0, w-l))
            assert chi == (gamma[0]-i+l+b2, gamma[1]-b2)+gamma[2:]
            assert rho == (sigma[0]-i+l-a,)+sigma[1:]
            counts['extra routes'] += 1
            counts['tied rows'] += int(w == v)
            counts['equal top degrees'] += int(x == g)
            counts['degree above i'] += int(w > i)
            counts['old path at same labels'] += int(
                strip(gamma, (sigma[0]-g,)+sigma[1:], i))
    # The original demand at each used cap. No restriction on the number
    # of copies of this cap in the full space.
    for l in {key[0] for key in used}:
        old = set()
        for gamma in remove(mu, l):
            for kappa in remove(gamma, i):
                assert kappa[0] <= v+p+j-l < j
                sigma = (kappa[0]+g,)+kappa[1:]
                assert strip(gamma, sigma, j)
                assert (gamma, sigma) not in old
                old.add((gamma, sigma))
                counts['old paths'] += 1
    return counts


def samples():
    for v, p, c in product((2, 3, 7), range(5), (0, 1, 3)):
        j = v+p+2*c+5
        h = j-c
        for g in sorted({1, 2, p+1}):
            i = j+g
            for w in sorted({v, v+1, j-1, j, i+1, j+p}):
                m = i+j+p-w
                if m < max(i, w):
                    continue
                for tail in ((v,)*(h-4), (1,)*(h-4)):
                    yield i, j, (m, w, v)+tail
    for g, c, p in [(1, 2, 3), (4, 0, 4), (3, 1, 0)]:
        v = 5
        j = v+p+2*c+5
        for w in (v, j):
            yield j+g, j, (2*j+g+p-w, w, v, 4, 4, 3, 2)+(1,)*(j-c-8)


if __name__ == '__main__':
    stats = Counter()
    for i, j, mu in samples():
        stats['samples'] += 1
        stats.update(check(i, j, mu))
    print(dict(sorted(stats.items())))
