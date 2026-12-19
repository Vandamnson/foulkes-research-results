"""An independent extraction for the odd family in Section 13.

Keep the modes with a Z or X letter explicitly. For the remaining modes
of degree d=1 or 2 on d letters count the monomials in closed form.
"""
from collections import Counter
from itertools import product
from functools import cache
from pathlib import Path
from itertools import permutations
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"mixed-center"))
from mixed import mixed, direct
from restriction import compositions
assert __debug__


def insert(dic, shift, sign, caps, geometric):
    out = Counter(dic)
    for a, c in dic.items():
        if geometric and any(a[i] > cap-shift[i] for i, cap in enumerate(caps) if cap is not None):
            continue
        u = a
        while True:
            u = tuple(x+y for x, y in zip(u, shift))
            if any(v > cap for v, cap in zip(u, caps) if cap is not None):
                break
            out[u] += sign*c
            if not geometric:
                break
    return {m: c for m, c in out.items() if c}


@cache
def residual(d, s):
    # Variable order: site count, core letters, Z letters, X letters.
    # Small-group alternants use shifted targets. Group totals stay fixed.
    caps = (None,)*(d+1)+tuple(2+s-1-i for i in range(s))+tuple(2+s-i for i in range(s+1))
    core = list(range(1, d+1))
    z = list(range(d+1, d+1+s))
    x = list(range(d+1+s, len(caps)))
    dic = {(0,)*len(caps): 1}
    # Positive small letters never lose degree under these first factors.
    for i in core+z:
        for j in x:
            dic = insert(dic, tuple(int(k in (i,j)) for k in range(len(caps))),
                         -1, caps, False)
    for i in core:
        for j in z:
            dic = insert(dic, tuple(int(k == j)-int(k == i) for k in range(len(caps))),
                         -1, caps, False)
    # Put large shifts first to keep the intermediate dictionaries small.
    degrees = product(*(range(cap+1) for cap in caps[d+1:]))
    for w in sorted(degrees, key=sum, reverse=True):
        if not any(w) or sum(w[:s]) > 2*s or sum(w[s:]) > 2*(s+1):
            continue
        power = d+sum(w[s:])-sum(w[:s])
        if power < 0:
            continue
        for mode in compositions(power, d):
            dic = insert(dic, (1,)+mode+w, 1, caps, True)
    # Include the smaller Weyl denominators. Their negative exponents
    # would invalidate a simple degree truncation, so instead select at
    # shifted targets using the per-letter caps above.
    def shifts(t):
        for p in permutations(range(t)):
            yield (tuple(2+j-i for i, j in enumerate(p)),
                   (-1)**sum(a > b for i, b in enumerate(p) for a in p[:i]))
    signs = {a+b: i*j for a, i in shifts(s) for b, j in shifts(s+1)}
    out = Counter()
    for key, coef in dic.items():
        sign = signs.get(key[d+1:], 0)
        if sign:
            out[key[0], key[1:d+1]] += sign*coef
    return {k:c for k,c in out.items() if c}


def ground(n, wt):
    if n < 0 or min(wt) < 0 or sum(wt) != n*len(wt):
        return 0
    if len(wt) == 1:
        return 1
    assert len(wt) == 2
    return 1+min(wt)//2


def labels(s, b):
    a = b-1
    assert b % 2 and b >= 2*s+3
    return (b+3,)*(s+1)+(b+1,)*(a-2*s-2)+(b-1,)*s+(0,)


def odd(s, b, d):
    assert d in (1, 2)
    n = b-2+d
    c = b+1
    total = 0
    for (k, core), coeff in residual(d, s).items():
        need = tuple(c-a for a in core)
        value = ground(n-k, need)
        if d == 2:
            value -= ground(n-k, (need[0]+1, need[1]-1))
        total += coeff*value
    return total


def crosscheck():
    count = 0
    for s, b in ((0,3), (0,5), (0,7), (1,5), (1,7)):
        lam = labels(s, b)
        for d in (1, 2):
            n = b-2+d
            alpha = (b+1,)*d+(2,)*s
            beta = (2,)*(s+1)
            val = odd(s, b, d)
            assert val == mixed(n,d,1,alpha,beta)
            assert val == direct(n,b+1-d,lam[:-1])
            count += 1
    print(count, "three-way checks with direct plethysm and mixed characters")
    for s in (1, 2):
        for b in (48*s+27, 48*s+29):
            lam = labels(s,b)
            assert sum(lam) == b*(b-1)
            assert sum(max(0, h-b) for h in lam) == b+s
            a, t = (odd(s,b,d) for d in (1,2))
            assert 0 < a <= t
            print(f"b={b} s={s} M={b+s}   S={a} T={t}")


if __name__ == "__main__":
    crosscheck()
