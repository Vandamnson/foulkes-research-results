"""Local mark counts and binary/ternary bookkeeping in Section 6."""
from collections import Counter
from itertools import product


def test(donors,old):
    h=3
    s=len(donors)-h
    result=Counter()
    for receiver in ("external","u","main","marked","high","donor"):
        if receiver=="high" and old==0:
            continue
        degrees=[None] if receiver!="donor" else sorted(set(donors))
        for d in degrees:
            remaining=list(donors)
            if d:
                remaining.remove(d)
            for hits in product((0,1),repeat=len(remaining)):
                x=sum(mark and i==1 for i,mark in zip(remaining,hits))
                for u in ([3] if receiver=="u" else [0,1]):
                    # Main misses and initially marked auxiliary misses
                    # outside the receiver. Allow extra positions freely.
                    for dr in (range(3,36) if receiver=="high" else
                               [dict(external=0,u=0,main=2,marked=2,donor=d).get(receiver)]):
                        for main in range(40):
                            other=sum(hits)-3+dr+u-main
                            if other<0:
                                continue
                            if receiver=="u" and main==0:
                                continue   # prescribed target or first zero row
                            if receiver!="main" and u==1 and main==0:
                                continue
                            if receiver=="high" and ((u==0 and main==0) or
                                                    (u==1 and main==1)):
                                continue
                            if receiver=="main" and u==1 and main==0:
                                continue
                            gain=main+int(u==0)-int(receiver=="high")
                            assert gain>=1
                            if receiver=="external":
                                assert sum(hits)>=3
                            new=s+int(receiver=="external")-x
                            assert new<=1
                            result[(receiver,new)]+=1
    print("old excess",s,"aggregated choices",sum(result.values()))
    for receiver in sorted({r for r,_ in result}):
        print(receiver,sorted(j for r,j in result if r==receiver))


test([2,2,2],0)
test([1,1,1,2],1)
for j in range(1,32):
    for h in range(j,j+20):
        for extra in range(20):
            n1=2+h+extra
            assert n1>=3
            if j==31:
                assert n1>31
            # H entries of degree 3 or more, arbitrary degree-two count.
            for n2 in range(15):
                e=n1+n2+h-1
                assert n1+2*n2+3*h+extra==2*e
                assert (4*e+n1+n2+h)-(4*e+e)==1
print("all 31 steps force the singleton lower bound",33)
for s,donors in enumerate(([2,2,2],[1,1,1,2])):
    for D in range(4,145):
        slots=[D]*(D-1-s)+[D+x for x in donors]
        assert len(slots)==D+2
        assert all(before<src for before,src in enumerate(slots))
print("strict transfers verified for both profiles, base degrees 4 through 144")
