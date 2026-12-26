"""Area, cyclic slot counts, margins and exponent at the full power."""
from math import comb
from fractions import Fraction as Q


def test(v):
    b = 24*v
    a,p = b-1,b-2
    x,y = 21*v-3,3*v-2
    runs = [(b+2,x),(p,y),(20*v+2,1),(20*v,2),(0,1)]
    assert all(n%2==0 and count>0 for n,count in runs)
    assert all(n>=m for (n,_),(m,_) in zip(runs,runs[1:]))
    assert sum(count for _,count in runs)==a
    assert sum(n*count for n,count in runs)==a*b
    assert 12*(20*v+2)<=11*a
    assert p==a-1 and 2*y==6*v-4
    assert -2*a+4*x+60*v+2==4*p
    assert -b+4*x+60*v+2==5*p
    assert min(i*(a-x)+(4-i)*x for i in (1,3))>a
    pos = height = 0
    for (n,count),(m,_) in zip(runs,runs[1:]):
        height += count
        assert 0<height<a and (n-m)%2==0
        pos += height*((n-m)//2)
    assert divmod(pos,a)==(b//2,0)


def barrier(v):
    b = 24*v
    a,p = b-1,b-2
    x,y = 21*v-2,3*v-2
    assert x+y+3==a and (b+2)*x+p*y+36*v==a*b
    assert b%2==0 and 0<18*v<p
    assert -2*a+4*x+36*v==3*p and -b+4*x+36*v==4*p
    assert x<=Q(11,12)*a and 18*v<Q(11,12)*a
    assert min(i*(a-x)+(4-i)*x for i in (1,3))>a
    r2,r3 = b-x-44+27,2*x-b+44-54
    assert (r2,r3)==(3*v-15,18*v-14)
    assert 2*r2+r3+44==b and r2+r3+27==x
    assert 2*r2+3*r3==2*(24*v-18)+2*(6*v-18)


if __name__ == "__main__":
    for v in range(2,1002):
        test(v)
        barrier(v)
    tau = Q(7,8)
    assert min(i*(1-tau)+(4-i)*tau for i in (1,3))==Q(5,4)
    R0 = comb(4,2)+comb(5,2)
    R = comb(4,2)*5+comb(7,3)
    assert (R0,R,R-R0-2-5**2-4**2)==(16,65,6)
    print("1000 parameters, area and slot allocation checked")
    print("dimensions",R0,R,"gain",6)
    print("three-row family, 1000 parameters and two-generator counts checked")
