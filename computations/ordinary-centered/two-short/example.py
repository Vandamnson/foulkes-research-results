"""Area, limiting columns, parity distances and asymptotic gain in the six-position family."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def check(v):
    b=8*v
    a=b-1
    counted=((b+4,2*v-1),(b+2,4*v),(b-2,2*v-2))
    assert sum(n for x,n in counted)==a-2
    assert sum(n*x for x,n in counted)+4*v==a*b
    assert 0<4*v<a and all(not x%2 for x,n in counted)
    assert sum(n*max(0,b-x) for x,n in counted)==4*v-4
    assert sum(n*max(0,x-b-2) for x,n in counted)==4*v-2
    p=b-2
    gamma=[sum(n for x,n in counted if x>=p+i) for i in range(1,7)]
    assert gamma==[6*v-1]*4+[2*v-1]*2
    assert sum(gamma)+4*v-2*a==2*p
    assert sum(gamma)+4*v-b==3*p
    assert max(abs(x-t*a) for x,t in zip(gamma,tau))<=1
    # Squared flag minor construction. Test all cyclic usage counts.
    if v<=100:
        heights=[sum(n for x,n in counted+((4*v,1),) if x>=i) for i in range(2,b+5,2)]
        assert sum(heights)==a*b//2
        offset=0
        usage=[0]*a
        for h in heights:
            assert 1<=h<=a
            for j in range(h):
                usage[(offset+j)%a]+=2
            offset+=h
        assert usage==[b]*a


if __name__=="__main__":
    tau=[Q(3,4)]*4+[Q(1,4)]*2
    for v in range(2,1002):
        check(v)
    dist=min(sum(abs(x-t) for x,t in zip(bits,tau))
             for bits in product((0,1),repeat=6) if sum(bits)%2)
    R,R0=[sum(comb(6,i)*comb(f+i-s-1,i-s) for i in (2,4,6))
          for f,s in ((3,1),(2,2))]
    assert (dist,R,R0,R-R0-3-3**2-6**2)==(2,216,65,103)
    print("1000 family area and column checks, cyclic schedules through v=100")
    print("minimum distance, R, R0 and exponent gain",dist,R,R0,103)
