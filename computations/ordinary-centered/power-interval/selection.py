"""Near-pole orbits and the two singleton bounds. All site means are rational."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, prod
assert __debug__


@cache
def powers(b):
    return tuple(Q(2,3)**i*Q(1,4)**j for i in range(b+1) for j in range(b-i+1))


@cache
def means(f,epsilon,u):
    return sum(u*x/(1-epsilon*u*x) for x in powers(f))


def check(groups,peak,c,stats):
    # Equal prices within blocks. Include an orbit with any number of tiny bits.
    m=sum(r for r,y in groups)
    z=peak/prod(max(1,y)**r for r,y in groups)
    F=m+6
    n=lp=lm=axis=0
    h=[0]*len(groups)
    selected=0
    for I in product(*(range(r+1) for r,y in groups)):
        t=sum(I)
        count=prod(comb(r,i) for i,(r,y) in zip(I,groups))
        u=z*prod(y**i for i,(r,y) in zip(I,groups))
        E=(-1)**(c+t)
        assert E==-1 or u<1
        if E==1 and (u*3>=1 or (c==0 and not t)):
            selected+=count
            axis+=count*sum(u*Q(2,3)**k/(1-u*Q(2,3)**k) for k in range(F-t+1))
            stats["selected orbits"]+=1
        v=count*means(F-t,E,u)
        n+=v
        for j,(i,(r,y)) in enumerate(zip(I,groups)):
            h[j]+=v*Q(i,r)
        lp+=count*u*sum(powers(F-t-1))
        lm+=count*u*sum(powers(F-t+1))
        stats["rational orbit counts"]+=1
    assert n>=axis>=(selected-1)/Q(3)
    for value,(r,y) in zip(h,groups):
        if peak*y<=Q(1,16):
            assert value*(1-peak*y)<=lp*y
            stats["positive center bounds"]+=r
        if peak/y<=Q(1,16):
            assert (n-value)*(1-peak/y)<=lm/y
            stats["negative center bounds"]+=r
    stats["selected subsets"]+=selected
    stats["models"]+=1


def compressed(m):
    # c odd, P0=log 8. At Hamming distance l from the exterior maximum
    # the fugacity is 8(3/32)^l, and odd l give symmetric subsets.
    peak=Q(8)
    y=Q(3,32)
    selected=sum(comb(m,l) for l in range(1,m+1,2) if peak*y**l>=Q(1,3))
    assert selected==m
    A=peak*(1+y)**m
    other=sum(comb(m,l)*l*peak*y**l for l in range(m+1))
    assert other==A*m*y/(1+y)
    print("rank",m,"symmetric orbits",m//2,"symmetric subsets",2**(m-1),
          "selected subsets",selected)


if __name__=="__main__":
    stats=Counter()
    for p,q in product((1,2,3,4),repeat=2):
        check(((p,Q(256)),(q,Q(1,256))),Q(8),1-p%2,stats)
        check(((p,Q(3,2)),(q,Q(2,3))),Q(7,8),p%2,stats)
        check(((p,Q(200)),(2,Q(1)),(q,Q(1,200))),Q(9,10),0,stats)
    for k,v in sorted(stats.items()):
        print(k,v)
    assert min(stats.values())>0
    for m in (32,96,256,512):
        compressed(m)
