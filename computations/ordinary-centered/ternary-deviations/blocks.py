"""Two computations of the marked coefficient J over rational numbers."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, factorial as fac
from exact import alternant
from full import chi, classes
from cluster import parts
assert __debug__
x,u,z = F(4,5), F(2,3), F(5,6)
d = 4


@cache
def H(j,k):
    return sum((x**v*u**i)**k for v in range(j+1) for i in range(j-v+1))


def merge(a,b):
    return tuple(sorted(a+b, reverse=True))


@cache
def block(p,h):
    # One specific block on p red and h blue labels, aggregated by cycle types.
    m = p+h
    w = Counter()
    for k in range(1,m+1):
        if p%k or h%k:
            continue
        i,j = p//k,h//k
        f = z**k*H(d+j-i,k)/k
        for a,s in classes(i):
            for b,t in classes(j):
                w[tuple(k*l for l in a),tuple(k*l for l in b)] += f/(s*t)
    if p==0:
        w[(),(h,)] -= (1+x**h+u**h)/h
    elif h==0:
        w[(p,),()] -= (1+x**(-p)+u**(-p))/p
    elif h==p:
        w[(p,),(p,)] -= F(1,p)
    f = fac(p)*fac(h)/((z*H(d-1,1))**p*(z*H(d+1,1))**h)
    return {s:a*f for s,a in w.items() if a}


@cache
def Z(p,h):
    if p+h==0:
        return {((),()): F(1)}
    ans = Counter()
    for a in range(p+1):
        for b in range(h+1):
            if (p and not a) or (not p and not b):
                continue
            copies = comb(p-1,a-1)*comb(h,b) if p else comb(h-1,b-1)
            for (i,j),v in block(a,b).items():
                for (k,l),w in Z(p-a,h-b).items():
                    ans[merge(i,k),merge(j,l)] += copies*v*w
    return ans


def from_blocks(gamma,eta):
    p,h = sum(gamma),sum(eta)
    def value(a,b):
        return sum(v*chi(gamma,i)*chi(eta,j) for (i,j),v in Z(a,b).items())
    return value(p,h)*(z*H(d-1,1))**p*(z*H(d+1,1))**h/(fac(p)*fac(h))


def direct(p,h,degree):
    # Enumerate each auxiliary monomial type. Take any multiplicity of it
    # via Newton recursion on the first three letters, with no cycle classes.
    zero = (0,)*(p+h)
    w = {zero: F(1)}
    def update(indices,vals):
        nonlocal w
        nxt = Counter()
        for mon,c in w.items():
            for k,v in enumerate(vals):
                new = tuple(a+k*b for a,b in zip(mon,indices))
                if sum(new) <= degree:
                    nxt[new] += v*c
        w = nxt
    def labels(i,j=-1):
        return tuple(int(k in (i,j)) for k in range(p+h))
    for i in range(p+h):
        for t in (1,x,u):
            update(labels(i), (1,-F(1,t) if i<p else -t))
    for i in range(p):
        for j in range(p,p+h):
            update(labels(i,j), (1,-1))
    for mon in product(range(degree+1), repeat=p+h):
        if not 0<sum(mon)<=degree:
            continue
        cap = d+sum(mon[p:])-sum(mon[:p])
        v = [F(1)]
        for k in range(1,degree//sum(mon)+1):
            v.append(sum(v[k-l]*H(cap,l)*z**l for l in range(1,k+1))/k)
        update(mon,v)
    return w


def main():
    seen = both = signed = 0
    for p,h in ((0,0),(1,0),(0,1),(0,2),(2,0),(1,1),(2,1),(1,2),(2,2),(3,1),(1,3)):
        bound = 6 if p+h<=3 else 5
        w = direct(p,h,bound)
        for a in range(bound+1):
            for b in range(bound+1-a):
                for gamma in parts(a):
                    if len(gamma)!=p:
                        continue
                    for eta in parts(b):
                        if len(eta)!=h:
                            continue
                        ref = sum(c*v*w.get(i+j,F(0)) for i,c in alternant(gamma)
                                  for j,v in alternant(eta))
                        assert ref == from_blocks(gamma,eta), (gamma,eta)
                        seen += 1
                        both += int(p*h>0)
                        signed += int(ref<0)
    print('exact rational matches',seen,'both colors',both,'negative',signed)
    print('singleton ordinary factors', z*H(d-1,1), z*H(d+1,1))
    print('crossed coefficient for (1),(1)',from_blocks((1,),(1,)))
    assert both and seen>40


if __name__=='__main__':
    main()
