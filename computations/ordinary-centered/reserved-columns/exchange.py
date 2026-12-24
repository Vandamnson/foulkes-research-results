"""Scalar exchange with very many factors represented by exact batch counts."""
from collections import Counter
from random import Random
assert __debug__


def cost(n,m,offset=0):
    # n occurrences in groups of m at consecutive levels from offset.
    k,r=divmod(n,m)
    return m*k*(k-1)//2+k*r+n*offset


def scalar(t,percent,missing,f,seen):
    R=t**16
    a=100*R**5
    B=a*a//R
    Z=B//t**2
    P=a//R**4
    g=a*percent//100
    deficit=missing*a//(10*t**9)
    g0=g-deficit
    # The initial choice has two levels, with total scalar cost B-fZ.
    S=B-f*Z
    v,r=divmod(S,g0)
    assert v*(g0-r)+(v+1)*r==S
    pool=a//4
    m=R*t**2 if f==1 else R*t**2//f
    assert cost(pool,m)+S+cost(deficit,1)<=B
    if S>B-2*Z:
        drop=min(g0,10*a//t**2)
        freed=v*drop+min(r,drop)
        cutoff=R*t
        seen["saturated"]+=1
        seen["all initial factors released"]+=drop==g0
    else:
        drop=freed=0
        cutoff=t**12
        seen["ordinary cost"]+=1
    d=deficit+drop
    assert S-freed<=B-2*Z
    assert d<=pool//m*m and m>=cutoff
    q=(d+m-1)//m
    assert g0-drop+d==g
    assigned=S-freed+(g0-drop)*(4*P+q+1)+cost(d,m,4*P+1)
    assert assigned<=B-Z
    assert assigned+4*a*P<=B-a-2
    seen["several new levels"]+=q>=2
    seen["positive shortage in initial choice"]+=deficit>0
    seen["exact exchanges"]+=1


def supply(seen):
    rng=Random(1818)
    for _ in range(3000):
        k=rng.randrange(1,18)
        m=rng.randrange(2,60)
        groups=[(v,rng.randrange(1,2*m)) for v in range(rng.randrange(1,80)) for _ in range(k)]
        S=sum(v*j for v,j in groups)
        for u in (1,5,11,37,97):
            assert u*sum(j for v,j in groups if j<m)<=k*m*u*u+S
            seen["small pool bounds"]+=1


def combinatorics(seen):
    # Small sets of columns with one or more labels per block.
    rng=Random(9812)
    for _ in range(3000):
        w=rng.randrange(2,13)
        occ=[tuple(rng.sample(range(w),min(w,1+rng.randrange(5)*rng.randrange(2))))
             for _ in range(rng.randrange(2,100))]
        freq=Counter(x for A in occ for x in A)
        j,h=freq.most_common(1)[0]
        V=sum(freq.values())
        g=max(0,2*h-V)
        assert sum(A==(j,) for A in occ)>=g
        assert sum(len(A)==1 for A in occ)-g>=2*len(occ)-max(V,2*h)
        assert 2*g+V-g==max(V,2*h)
        seen["column counts"]+=1
        seen["positive imbalance"]+=g>0


if __name__=="__main__":
    seen=Counter()
    for t in (8,10,16,23,32):
        for percent in (2,4,13,25,45,50,70,95):
            for missing in (0,1,2,5,9):
                for f in (1,2,4,8,16,32):
                    scalar(t,percent,missing,f,seen)
    supply(seen)
    combinatorics(seen)
    for k,v in sorted(seen.items()):
        print(k,v)
    assert seen["all initial factors released"] and seen["positive imbalance"]
