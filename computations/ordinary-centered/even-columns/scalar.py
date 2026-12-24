"""Finite stress tests of the scalar reservation and distinct-pair assignments."""
from collections import Counter
from fractions import Fraction
from random import Random
assert __debug__


def reserve(C,a,B,z,pairs):
    S=sum(v for i,v in pairs)
    assert sum(i for i,v in pairs)<=C*a and S<=B+C*a
    if S<=B-2*z:
        return S,0,None
    ordered=sorted(pairs,key=lambda t:Fraction(t[1],t[0]),reverse=True)
    cost=size=0
    for i,v in ordered:
        if cost+v>=3*z:
            assert size*S<=cost*C*a
            assert S-cost-v<=B-2*z
            return S-cost-v,size,(i,v)
        cost+=v
        size+=i
    raise AssertionError("insufficient scalar room")


def arithmetic(seen):
    rand=Random(703)
    # R is a perfect 24th power, so all scalar quantities here are integral.
    for t in (4,5,8,11,17):
        R=t**24
        C=4
        a=R**7
        B=a*a//R
        z=B//t**4
        P=a//R**4
        for S in (B+C*a,B,B-1,B-2*z+1,B-2*z,B//4,0):
            for n in (1,3,23,77,203):
                for j in range(20):
                    val=[rand.randrange(1,1000) for _ in range(n)]
                    levels=[x*S//sum(val) for x in val]
                    levels[-1]+=S-sum(levels)
                    pairs=[(rand.randrange(2,a//(n+1)),v) for v in levels]
                    rem,size,last=reserve(C,a,B,z,pairs)
                    seen["scalar inputs"]+=1
                    seen["reservation needed"]+=last is not None
                    seen["nonempty removals before last"]+=size>0
                    seen["last exceeds small row scale"]+=last is not None and last[0]>a//t**3
                    seen["above final budget at entry"]+=S>B-a-2
                    assert rem+4*P*C*a<=B-a-2
                    assert size<=4*C*a//t**4
                    assert size+a//t**3<= (4*C+1)*a//t**3


def distinct(seen):
    rand=Random(9911)
    for n in (6,11,70,127):
        for w in (59,181,243):
            for j in range(40):
                total=n*w+rand.randrange(n)
                D=Fraction(total,n)
                u=2+48*n//w
                old={(rand.randrange(w//2,2*w+1),rand.randrange(1,u+1)) for _ in range(n)}
                used=set()
                left=total
                err=0
                for r in range(n,1,-1):
                    def choices():
                        for i in range(w-w//8-1,w+w//8+3):
                            if abs(i-D)>D/8 or (i-D)*err>0:
                                continue
                            for v in range(1,u+1):
                                if (i,v) in old or (i,v) in used:
                                    continue
                                if r==2 and (left-i==i or (left-i,v) in old or (left-i,v) in used):
                                    continue
                                yield i,v
                    i,v=next(choices())
                    used.add((i,v))
                    err+=i-D
                    left-=i
                    assert abs(err)<=D/8
                    if r==2:
                        used.add((left,v))
                assert len(used)==n and not old.intersection(used)
                assert sum(i for i,v in used)==total and sum(v for i,v in used)<=n*u
                assert all(D/2<=i<=2*D for i,v in used)
                seen["distinct assignments"]+=1


if __name__=="__main__":
    seen=Counter()
    arithmetic(seen)
    distinct(seen)
    for k,n in sorted(seen.items()):
        print(k,n)
    assert seen["last exceeds small row scale"] and seen["nonempty removals before last"]
