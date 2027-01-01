"""Integer tests for the schedule in Several.md."""

from math import comb
from random import Random

def test(a,b,n,slots):
    t = sum(slots)
    d = b-a
    assert a>=max(128,8*n+64) and b>=2*(n+14)**2 and d>=0
    assert t<=a-n-(d==0 and a%2==1)
    J = a//8
    hi = sorted((k for k in slots if k>J),reverse=True)
    lo = sorted((k for k in slots if k<=J),reverse=True)
    U = t-len(slots)
    w = len(hi)
    assert w<=7
    M = min(J,U-w)
    assert M>=0
    singleton = []
    if d==0 and M+w<J:
        if a-t>=n+1:
            M+=1
        else:
            singleton=[lo.pop()]
            assert singleton==[1]
    states=set()
    p=d+n
    r=a
    for k in hi:
        p += 2
        r -= 1
        assert b-k>=p-2
        states.add("two")
    for k in [0]*M+singleton+lo:
        p += 1
        r -= 1
        c=b-k-p+2
        h=r-c
        assert c>=1 and h>=1
        if p-2==h:
            assert (b-k)%2 and r>=3*h+1
            states.add("odd")
        else:
            assert p-2>h
            if r>=3*h+1:
                states.add("transfer")
            else:
                assert p-2>=comb(2*h+2,2)
                states.add("interpolate")
    m=p-(b-r)
    assert p<=b and 3<=m<=r and b>=(m+1)**2-3
    return states


def samples(a,t,rng):
    J = a//8
    yield []
    for size in sorted(set([1,2,3,6,7,8,J//2,J-1,J,J+1,J+2,t//2,t])):
        c,rem = divmod(t,size)
        yield [size]*c+([rem] if rem else [])
    for zeros in [0,1,2,3,J-1,J,J+1,t//2]:
        if zeros+1<=t:
            yield [1+zeros]+[1]*(t-1-zeros)
    for _ in range(4):
        left=t
        slots=[]
        while left>0:
            k=rng.randint(1,min(left,J+1))
            slots.append(k)
            left-=k
        yield slots

if __name__=="__main__":
    rng=Random(271828)
    count=0
    states=set()
    for n in range(3,24):
        bottom=max(128,8*n+64)
        B=2*(n+14)**2
        for a,b in [(bottom,B),(bottom+1,B),(B,B),(B+1,B+1),(B+1,B+2)]:
            t=a-n-(a==b and a%2==1)
            for slots in samples(a,t,rng):
                count+=1
                states.update(test(a,b,n,slots))
    print("schedules",count)
    print("branches",sorted(states))
