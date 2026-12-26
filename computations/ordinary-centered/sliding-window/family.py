"""Run-length tests for the positive family and exact exponent."""
from math import comb
from fractions import Fraction as Q


def check(n,v):
    b = 24*v
    a = b-3*n
    p = b-2
    top,middle = 14*v-n-2,10*v-2*n-2
    runs = [(b+4,top),(p,middle),(20*v+4,1),(20*v,2),(0,1)]
    assert sum(x*l for x,l in runs)==a*b and sum(l for x,l in runs)==a
    assert all(x%2==0 and l>=1 for x,l in runs)
    assert all(x>=y for (x,l),(y,h) in zip(runs,runs[1:]))
    assert p==max(a+1,b-2)
    assert sum(l*max(0,b-x) for x,l in runs[:2])==2*middle
    assert sum(l*(x//2) for x,l in runs)==a*(b//2)
    # Each pair of adjacent columns has the same height.
    count = 0
    h = 0
    for (x,l),(y,_) in zip(runs,runs[1:]):
        h += l
        assert h<=a and (x-y)%2==0
        count += (x-y)//2*h
    assert divmod(count,a)==(b//2,0)
    assert min(i*(a-top)+(6-i)*top for i in (1,3,5))>a
    assert -2*a+6*top+60*v+4==4*p
    assert (3*n-2)*b+6*top+60*v+4==(3*n+4)*p


if __name__ == "__main__":
    for v in range(2,302):
        check(1,v)
    for n in range(1,101):
        check(n,2**(n*n))
    tau = Q(7,12)
    assert min(i*(1-tau)+(6-i)*tau for i in (1,3,5))==Q(8,3)
    R0 = sum(comb(6,i)*comb(4+i-2-1,i-2) for i in (2,4,6))
    R = sum(comb(6,i)*comb(7+i,i+1) for i in (0,2,4,6))
    exponent = R-R0-4-7**2-6**2
    assert (R0,R,exponent)==(200,9913,9624)
    print("300 fixed-gap and 100 growing-gap parameters checked")
    print("fixed-gap dimensions",R0,R,"gain",exponent)
