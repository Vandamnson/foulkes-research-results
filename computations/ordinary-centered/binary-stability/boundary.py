"""Verify the extra monomials, two limiting examples, and the moment obstruction."""
from orbits import stable
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"rectangle-window"))
from moments import test as moment_test
assert __debug__


def witness(h, v):
    # Each entry is (multiplicity, Z degree, X degree, first x, second x).
    e = h-v+2
    def P(i, n=1):
        return (n,1,1,2*int(i==1),2*int(i==2))

    def Q(i, n=1):
        return (n,0,1,3*int(i==1),3*int(i==2))

    if v <= h < 2*v:
        j = h-v
        k = min(v-j, (v+1)//2)
        m = min(j, v+1-2*k)
        return [P(1,k),P(2,v-j-k), (m,2,1,1,0), (j-m,2,1,0,1)], v+1-2*k-m
    if h == 2*v:
        return [(v-1,2,1,1,0),(1,2,0,0,0),Q(1)], 0
    if h == v-1:
        k = (h+2)//2
        return [P(1,k),P(2,h-k),Q(2)], h+2-2*k
    assert e == 0
    if h % 2 == 0:
        return [P(1,h//2),P(2,h//2),Q(1),Q(2)], 0
    if h == 1:
        return [P(1),(1,0,2,1,3)], 0
    return [P(1,(h+3)//2),P(2,(h-3)//2),Q(2,2)], 0


def check(h, v):
    modes, first = witness(h,v)
    e = h-v+2
    assert 0 <= first <= e
    assert all(n >= 0 and a+b == 2+t-s for n,s,t,a,b in modes)
    assert sum(n*s for n,s,t,a,b in modes) == h
    assert sum(n*t for n,s,t,a,b in modes) == v
    assert sum(n*(a-b) for n,s,t,a,b in modes)+2*first-e == 0
    assert any(n and t == 1 and s <= 1 and min(a,b) == 0 for n,s,t,a,b in modes)


if __name__ == "__main__":
    count = 0
    for v in range(1, 401):
        for h in range(max(0, v-2, 2-v), 2*v+1):
            check(h,v)
            count += 1
    print(count, "extra monomials balanced with a bracket outside the source image")
    for s, reference in ((1,(2,17)), (2,(3,122))):
        pair = tuple(stable(d,0,(2,)*s,(2,)*(s+1)) for d in (1,2))
        assert pair == reference
        print(f"s={s} onset={4*s+7}   (A,B)={pair}")
    print("Universal moment equations below the necessary linear degree")
    for d,m,n in ((2,4,2), (2,6,4), (3,4,6)):
        assert (m+n)%2 == 0 and n >= d*(d-1) and n < (d-1)*m
        moment_test(d,m,n,False)
