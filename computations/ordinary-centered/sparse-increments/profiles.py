"""Exhaust the four profile constructions on short binary partitions."""
from itertools import combinations_with_replacement
from functools import cache
from collections import Counter

def plus(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,r in enumerate(a):
        for j,s in enumerate(b):c[i+j]+=r*s
    return tuple(c)

@cache
def binary(profile):
    # Weight polynomial of the product of symmetric powers, sorted by
    # second exponent. Split off the group at the largest occupied degree.
    if not profile:return (1,)
    d=profile[-1]
    m=profile.count(d)
    row=poly(m,d)
    return plus(binary(profile[:-m]),row)

@cache
def poly(m,d):
    if m==0 or d==0:return (1,)
    v=list(poly(m,d-1))+[0]*m
    for j,x in enumerate(poly(m-1,d)):v[j+d]+=x
    return tuple(v)

def images(profile,excess):
    # For each kind, mark a degree if necessary and count projected
    # copies by binary Pieri. excess = r - n.
    C=profile.count(2)
    if C:yield 1,0,profile[1:],excess+1,1
    if C>=2:yield 2,0,profile[2:],excess+3,2
    for d in sorted(set(profile[C:])):
        v=list(profile[C:])
        v.remove(d)
        shifts=sum(t>=d for t in v)
        if C:
            # t ranges from 2 through d+i for each intermediate i=0,1,2.
            copies=sum(d+i-1 for i in range(3))
            yield 3,d,tuple(v),excess+2*C+len(v)-shifts,copies
        else:
            yield 4,d,tuple(v),excess+len(v)-shifts,d-1

def check(H):
    a=100*H
    n=a+1
    profiles=steps=coefficients=0
    cases=Counter()
    start=4*H+5
    for l in range(1,H+1):
        for original in combinations_with_replacement(range(2,H+1),l):
            D=sum(original)
            if D<start:continue
            profiles+=1
            C=original.count(2)
            source=binary(original)
            for excess in range(H+1):
                r=excess+n
                assert r>=D and r>6*C
                # For mu=(r+D-t,t), the long donor makes the input
                # multiplicity exactly source[t] by binary weight subtraction.
                total=[0]*(D+1)
                for case,d,v,extra,copies in images(original,excess):
                    assert extra>=0
                    steps+=1
                    cases[case]+=1
                    out=sorted([x+int(x>=d) for x in v]+([d] if d else []))
                    assert out and (not d or out.count(d)==1)
                    out[-1]+=extra
                    p=n-len(out)-1
                    assert p>=D and p+2+sum(out)==r+D
                    assert 3<=min(out)<=max(out)<=5*H+4<=p-4
                    # Invert using only the record and output list.
                    old=out.copy()
                    old[-1]-=extra
                    if case<3:
                        old=[2]*case+[t-1 for t in old]
                    else:
                        old.remove(d)
                        old=sorted([2]*C+[d]+[t-int(t>d) for t in old])
                    assert tuple(old)==original
                    target=binary(tuple(out))
                    # The new donor has character (xy)^2 h_(p-2).
                    for t in range(start,D+1):
                        if t-2<len(target):total[t]+=copies*target[t-2]
                for t in range(start,D+1):
                    assert 0<source[t]<=total[t]
                    coefficients+=1
    assert set(cases)=={1,2,3,4} or H<=6
    return profiles,steps,coefficients,*(cases[i] for i in range(1,5))

if __name__=='__main__':
    print('H profiles images binary-comparisons single pair merged no-doubles')
    for H in range(5,10):
        print(H,*check(H),flush=True)
        binary.cache_clear()
