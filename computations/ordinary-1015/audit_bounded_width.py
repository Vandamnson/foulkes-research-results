"""Independent coverage and ternary-character checks for the width-13 certificate."""
from functools import cache
from itertools import permutations
from pathlib import Path
from math import factorial,prod
from fractions import Fraction

BASE = Path(__file__).resolve().parent
W = 13
MOD = 2**64


@cache
def gaussian(h, w):
    if h == 0 or w == 0:
        return (1,)
    a,b = gaussian(h,w-1), gaussian(h-1,w)
    result = [0]*(h*w+1)
    for i,v in enumerate(a):
        result[i] += v
    for i,v in enumerate(b,w):
        result[i] += v
    return tuple(result)


def count_width(a,b,w):
    # Removing the top tail row w leaves any partition in an (a-2)-by-w
    # box of size at most ab-2w, exactly the first-row admissibility test.
    return sum(gaussian(a-2,w)[:max(0,a*b-2*w+1)])


def ternary(outer,inner):
    cap=W+2
    table=[[[0]*(cap+1) for _ in range(cap+1)] for _ in range(outer+1)]
    table[0][0][0]=1
    for z in range(min(inner,cap)+1):
        for y in range(min(inner-z,cap)+1):
            for j in range(1,outer+1):
                for s in range(y,cap+1):
                    for t in range(z,cap+1):
                        table[j][s][t] += table[j-1][s-y][t-z]
    return table[-1]


def coefficient(weight,shape):
    total=0
    for p in permutations(range(3)):
        v=[part+p[i]-i for i,part in enumerate(shape)]
        if min(v)<0:
            continue
        sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        total+=sign*weight[v[1]][v[2]]
    return total


def parse(line):
    x=line.split()
    return dict(zip(x[::2],map(int,x[1::2])))


def main():
    records=[parse(line) for line in (BASE/'width-13-full-results.txt').read_text().splitlines()]
    pairs={(a,b) for a in range(3,W) for b in range(a+1,W+1)}
    assert len(records)==len(pairs) and {(r['a'],r['b']) for r in records}==pairs
    rank_three=0
    for r in records:
        a,b=r['a'],r['b']
        assert r['violations']==0 and r['width_at_most']==W
        assert r['boundary']==count_width(a,b,W)
        assert r['total']==sum(count_width(a,b,w) for w in range(W+1))
        if a==3:
            u,v=ternary(a,b),ternary(b,a)
            checksum=equal=0
            for w in range(W+1):
                for z in range(w+1):
                    parts=(a*b-w-z,w,z)
                    if parts[0]<w:
                        continue
                    s,t=coefficient(u,parts),coefficient(v,parts)
                    assert t>=s>=0
                    checksum=(checksum*1000003+17*s+t)%MOD
                    equal+=s==t
                    rank_three+=1
            assert (checksum,equal)==(r['checksum'],r['equal'])
    # Independently computed adjacent-width signs and the direct cycle computation.
    ref=parse((BASE/'width-13-result.txt').read_text().splitlines()[-1])
    direct=next(r for r in records if r['a']==12)
    assert (ref['total'],ref['equal'],ref['checksum'])==(
        direct['boundary'],direct['boundary_equal'],direct['boundary_checksum'])
    for n in range(2,W+1):
        d=n-1
        box=prod(Fraction(W+j-i,j-i) for i in range(d) for j in range(d,2*d))
        assert box*factorial(n)**2<2**256
    print(f"{len(records)} pairs; {sum(r['total'] for r in records):,} shapes; "
          f"{rank_three} ternary pairs verified by direct weights; "
          f"{ref['total']:,} coefficients per side checked by the adjacent-width checksum.")


if __name__=='__main__':
    main()
