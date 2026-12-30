"""Integer checks for the inequalities and rounding in Sections 5–8."""
from collections import Counter
from math import isqrt
from random import Random

assert __debug__
rng=Random(20261231)
counts=Counter()


def ceil_sqrt(n):
    return isqrt(n-1)+1


def bound(c,B,r):
    return (ceil_sqrt((c*r)**2*B)+c*B+r-1)//r


def points(lo,hi):
    if lo<=hi:
        return sorted({lo,hi,rng.randint(lo,hi)})
    return []


def check(a,B,v,ell):
    z=a.bit_length()
    assert a<512*B**2 and a>=2**130*B*z*z
    assert B>2**121*z*z
    assert 2*ell*v>a and ell<=B and v<=1024*B
    r=a//(2**18*v)
    D=bound(2**14*z,B,r)
    W=bound(16,B,r)
    assert 2**17*r<ell and r>=1 and 2**19*r*v>=a
    assert 4*((r+2)*v+3*B)<a
    assert W*min(r,W//2)>=16*B
    assert D//2-2*ceil_sqrt(B)-1>=100*z*W
    assert 200*z>=60*z+(2*B+1).bit_length()
    if v>2**20*ell:
        assert v*v>2**19*a and 2**30*D<v
        lo=(v+2**14-1)//2**14
        hi=v//2**13
        assert hi-lo+1>ell and lo//8-4>ell+1
        for p in points(lo,hi):
            assert p>64*ell and v-3*p>ell and ell+p<=B
            assert ell+p-r-p//8>D
            counts["cubic choices"]+=1
        return
    assert ell**2>2**108*B*z*z
    assert 2**30*D<ell and (r+D)*2**16<ell
    counts["regular estimates"]+=1
    if v<ell-r-D:
        return
    Q=ell//(2**14*z)
    assert Q*Q>=81*B and (Q-1)*a>=64*B*v
    assert v>=3*Q and 2*v<=2**23*B
    extra=r+D+4+(2*B+Q-1)//Q
    shifted=2+(2*extra)//Q
    C=2*shifted+3
    Jlo=ell//Q-2-C
    assert 2*Q*Jlo>=ell and Jlo>=8192*z
    limit=2*B//Q
    assert 10*(ell-r-D-1-4-2*extra)>=9*ell
    assert 9*ell//10>=3*limit
    assert 8192*z>=3000*(a+1).bit_length()
    counts["consecutive interval estimates"]+=1


for z in (300,319,400,500,768,1024):
    for a in points(2**(z-1),2**z-1):
        for B in points(isqrt(a//512)+1,a//(2**130*z*z)):
            for v in points(a//(2*B)+1,1024*B)+points(isqrt(a),min(1024*B,2**24*isqrt(a))):
                low=a//(2*v)+1
                near=[x for x in (v//2**20-1,v//2**20,v//2**20+1,v) if low<=x<=B]
                for ell in points(low,B)+near:
                    check(a,B,v,ell)
                    counts["parameter selections"]+=1

for k,v in sorted(counts.items()):
    print(k,v)
assert len(counts)==4
