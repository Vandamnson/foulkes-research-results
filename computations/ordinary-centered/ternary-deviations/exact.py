"""Check the separated site sum (5) against ordinary cycle traces."""
from collections import Counter
from functools import cache
from itertools import permutations, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'common-roots'))
from full import ordinary
from cluster import G, parts
assert __debug__


def alternant(shape):
    for p in permutations(range(len(shape))):
        target = tuple(h + p[i] - i for i, h in enumerate(shape))
        if min(target, default=0) < 0:
            continue
        parity = sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        yield target, (-1)**parity


@cache
def correction(M, Q, gamma, eta, contract):
    # Variables in order x, u, P and R. First apply the two small Weyl formulas.
    f = Counter()
    for p, a in alternant(gamma):
        for h, b in alternant(eta):
            f[(M,Q)+p+h] += a*b
    e = range(2, 2+len(gamma))
    t = range(2+len(gamma), 2+len(gamma)+len(eta))
    factors = [(0,-1),(1,-1),(1,0)] + [(i,j) for i in e for j in (-1,0,1)]
    if contract:
        factors.extend((j, i) for j in t for i in (-1,0,1,*e))
    for i,j in factors:
        for mon, a in list(f.items()):
            if not a:
                continue
            w = list(mon)
            w[i] -= 1
            if j >= 0:
                w[j] += -1 if i in t else 1
            if min(w[2:], default=0) >= 0:
                f[tuple(w)] -= a
    # Sort within each alphabet.
    out = Counter()
    for w, a in f.items():
        if a and min(w) >= 0:
            out[(w[0],w[1],tuple(sorted((w[j] for j in e), reverse=True)),
                 tuple(sorted((w[j] for j in t), reverse=True)))] += a
    return tuple((h,a) for h,a in out.items() if a)


@cache
def splits(shape, k):
    return tuple((sum(p), tuple(sorted((v-k*i for v,i in zip(shape,p)), reverse=True)))
                 for p in product(*(range(t//k+1) for t in shape)))


@cache
def nonscalar(k,d,M,Q,p,h):
    # Newton recurrence for the complete character of exactly k nonscalar sites.
    if not k:
        return int(M == Q == sum(p) == sum(h) == 0)
    if k > Q + sum(p) + sum(h) or M+Q+sum(p)-sum(h) > k*d:
        return 0
    total = 0
    for t in range(1,k+1):
        for i, a in splits(p,t):
            for j, b in splits(h,t):
                cap = d+j-i
                for u in range(int(i+j == 0), min(cap,Q//t)+1):
                    for v in range(min(cap-u,M//t)+1):
                        total += nonscalar(k-t,d,M-t*v,Q-t*u,a,b)
    assert total % k == 0
    return total//k


@cache
def raw(n,d,M,Q,p,h):
    return sum(c*nonscalar(k,d,M-j,Q,p,h)
               for k in range(min(n,Q+sum(p)+sum(h))+1)
               for j,c in enumerate(G(d,n-k)[:M+1]))


def shifted(lam,n,c,r,contract=True):
    A,B,q,*tail = lam + (0,)*(n-len(lam))
    gamma = tuple(i-r for i in tail if i>r)
    eta = tuple(r-i for i in tail[::-1] if i<r)
    assert q>r and r%2==0
    return sum(a*raw(n,c-r,*h) for h,a in correction(B-r,q-r,gamma,eta,contract))


def reference(lam,n,c):
    w = ordinary(n,c,lam[2:])
    return w[lam[1]]-w[lam[1]-1]


def main():
    seen = Counter()
    # Test all diagrams with small deviation on these grids, including tied top rows.
    for a,b,r,limit in ((3,4,2,2),(4,5,2,4),(5,6,2,4),(4,6,2,5),
                         (5,6,4,5),(6,7,2,4)):
        before = seen['values']
        for lam in parts(a*b):
            if not 3 <= len(lam) <= a or lam[2] <= r:
                continue
            tail = lam[3:] + (0,)*(b-len(lam))
            if sum(abs(i-r) for i in tail)>limit or sum(lam[2:])>14:
                continue
            for n,c in ((a,b),(b,a)):
                val = shifted(lam,n,c,r)
                target = reference(lam,n,c)
                assert val == target, (lam,n,c,r,val,target)
                seen['values'] += 1
                seen['positive'] += val>0
                seen['tied'] += lam[1]==lam[2]
                seen['both'] += max(tail)>r and min(tail[:n-3],default=r)<r
                seen['loss'] += val != shifted(lam,n,c,r,False)
                seen['missing'] += n>len(lam)
        print('a b r', a,b,r, 'values',seen['values']-before)
        nonscalar.cache_clear()
        raw.cache_clear()
    print('exact matches',seen['values'],'positive',seen['positive'],'tied B,q',seen['tied'])
    print('both colors',seen['both'],'missing rows',seen['missing'])
    print('changed by omitting contractions',seen['loss'])
    assert all(seen[k]>0 for k in ('positive','both','missing','tied','loss'))


if __name__ == '__main__':
    main()
