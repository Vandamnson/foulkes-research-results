"""Check the positive source family, paired columns and comparison exponent."""
from math import comb
from fractions import Fraction as Q


def check(v):
    b = 24*v
    a,p = b-4,b-6
    x,y = 15*v-4,9*v-4
    runs = [(b+6,x),(p,y),(20*v,3),(0,1)]
    assert sum(n*m for n,m in runs)==a*b and sum(m for n,m in runs)==a
    assert all(n%2==0 and m>=1 for n,m in runs)
    assert all(n>=t for (n,m),(t,l) in zip(runs,runs[1:]))
    assert p==a-2 and all(p<=n<=b+6 for n,m in runs[:2])
    assert sum(m*max(0,a+1-n) for n,m in runs[:2])==3*y
    count = height = 0
    for (n,m),(t,_) in zip(runs,runs[1:]):
        height += m
        assert height<=a and (n-t)%2==0
        count += (n-t)//2*height
    assert divmod(count,a)==(b//2,0)
    assert min(i*(a-x)+(12-i)*x for i in range(1,12,2))>a
    assert -6*a+12*x+60*v==4*p
    assert -2*b+12*x+60*v==8*p
    if v<=12:
        slots = [0]*a
        pos = height = 0
        for (n,m),(t,_) in zip(runs,runs[1:]):
            height += m
            for _ in range((n-t)//2):
                ids = {(pos+i)%a for i in range(height)}
                assert len(ids)==height
                for i in ids:
                    slots[i] += 1
                pos += height
        assert slots==[b//2]*a


def smallest(v):
    a,b = 4*v,4*v+2
    x,y = 3*v,v-1
    assert x+y+1==a and x*(b+2)+y*(b-2)==a*b
    assert x*2-y*2==b and b%2==0 and b-2==a
    assert min(j*(a-x)+(4-j)*x for j in (1,3))==3*a//2
    assert (b-2)*(x+y)//2+2*x==a*(b//2)
    assert 4*x==a+2*a and 4*x==3*b-6


if __name__ == "__main__":
    for v in range(2,502):
        check(v)
        smallest(v)
    tau = Q(5,8)
    assert min(i*(1-tau)+(12-i)*tau for i in range(1,12,2))==Q(19,4)
    R0 = sum(comb(12,i)*comb(4+i-6-1,3) for i in range(6,13,2))
    R = sum(comb(12,i)*comb(8+i-2-1,7) for i in range(2,13,2))
    exponent = R-R0-6-8**2-12**2
    assert (R0,R,exponent)==(8268,1616384,1607902)
    print("500 parameters checked, explicit slot allocation through v=12")
    print("dimensions",R0,R,"gain",exponent)
    R0 = sum(comb(4,i) for i in (2,4))
    R = sum(comb(4,i)*comb(i+2,2) for i in (0,2,4))
    assert (R0,R,R-R0-3-3**2-4**2)==(7,52,17)
    print("gap two, 500 parameters checked, dimensions",R0,R,"gain",17)
