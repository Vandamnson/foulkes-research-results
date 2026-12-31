"""Check the direct increment tables, shifts, group recovery and constants."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random

rng = Random(20270101)


def test(a, g, case, reps):
    i = a+g
    L = a//32
    D = L//4
    stats = Counter()
    for trial in range(reps):
        if case=='A':
            ell = rng.choice((L, a, rng.randrange(L, a+1)))
            j = rng.choice((ell, a, rng.randrange(ell, a+1)))
            v, p, R, r = 0, 0, j+1, ell+1
        elif case=='B':
            ell = rng.choice((1,L-1,rng.randrange(1,L)))
            j = rng.choice((4*L, a, rng.randrange(4*L,a+1)))
            v, p, R, r = 0, L, j+1-L, ell+L+1
        else:
            ell = rng.choice((2,L-1,rng.randrange(2,L)))
            j = rng.choice((ell,4*L-1,rng.randrange(ell,4*L)))
            v = rng.choice((a+1,i,rng.randrange(a+1,i+1)))
            p, R, r = 8*L, j+v-8*L, ell+8*L
        t,k = i-r,j-ell
        assert 0<=t<i and L+1<=r<=i
        u = rng.choice((i-D, i-g, rng.randrange(i-D, i-g+1)))
        if case=='C':
            ylo,yhi = 5*L,6*L
        elif R<=2*L:
            ylo,yhi = L//4+1,5*L//8
        else:
            ylo,yhi = 5*L//8+1,L
        y = rng.choice((ylo,yhi,rng.randrange(ylo,yhi+1)))
        x = R-y
        old = []
        limit = min(ell-1-(case=='C'),L//(160*g))
        for _ in range(rng.randrange(limit+1)):
            old.append(rng.choice((u, y, i, u+g+1, rng.randrange(100,i+1))))
        old = [w for w in old if w<=i and not u<w<=u+g]
        lowered = [z-g*(z>u) for z in old]
        X = x + sum(old)-sum(lowered)
        assert 0<x<=X<=u and y<=u and all(z<=a for z in lowered)
        if X==y or X in lowered:
            continue
        if case=='C':
            r0 = i+v-2*p-t-x
            assert r0==y-k and L<r0<=6*L and x>a//2
            assert t+x==i-r0+v-2*p
        else:
            r0 = max(D+1,r-x)
            assert r0<=min(y,r,i-x)
            assert k-2*p==(y-r0)+(t+x-i+r0)
        assert i-r0>=max(t,x)
        beta = sorted(lowered+[X,y])
        # Given the fixed group and candidate y, reconstruct j, ell,
        # old positions and original linear count.
        x1 = X-g*sum(z>u for z in beta)
        ell1 = i-t-p-(case!='C')
        j1 = x1+y+p-v-(case!='C')
        assert (x1,ell1,j1,j1-ell1)==(x,ell,j,k)
        beta.remove(X)
        beta.remove(y)
        assert sorted(z+g*(z>u) for z in beta)==sorted(old)
        stats['checked'] += 1
        stats['shift'] += (X>x)
        stats['multiple y'] += (y in old)
        stats['v<i'] += (case=='C' and v<i)
    return stats


if __name__=='__main__':
    # Deliberately scaled examples. Only the large-case inequalities
    # and recovery are tested here, not multiplicities or cohomology.
    total=Counter()
    for case in 'ABC':
        stats = Counter()
        for a,g in product((32*1600,32*1600+31,32*1800+17),(1,2,4,7)):
            stats.update(test(a,g,case,300))
        print(case,dict(sorted(stats.items())))
        total.update(stats)
    assert min(total.values())>0
    upper = (Fraction(1,10)+Fraction(66,10000))/(
        (1-Fraction(99,2490))*(Fraction(3,8)-Fraction(1,1000)-Fraction(1,20)))
    assert upper<Fraction(1,2)
    print("large group fraction at most",upper)
