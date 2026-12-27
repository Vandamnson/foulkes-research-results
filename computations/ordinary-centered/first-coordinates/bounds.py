"""Rational upper bounds in Sections 4, 5 and 6, including both cutoffs."""
from fractions import Fraction as F
assert __debug__


def width():
    eps=F(1,4000)
    de=F(1,10**12)  # upper bound for d/b
    G=F(1,4)+eps+13*de
    assert G<F('0.251')
    root=F(2,10**7)
    # g/b < .251, d/b <= 10^-12 / d^3 and d>=2
    assert G*de/8<root**2
    gap=4*eps+52*de
    D=2*gap+40*root+60*de
    assert D<F('0.00201')
    assert (1-20*root-30*de)/4>F('0.2499')
    assert 3*G+7*D/2+24*root+91*de<1
    f=9*D/2+24*root+89*de
    J=gap+7*D/2+24*root+92*de
    assert f<F('0.0091') and J<F('0.0081')
    E=F('0.00001')
    assert (E-20000*de)**2>224**2*2*D*de/4 and E>20000*de
    t=23*F('0.0081')+23*F('0.00201')+E+13*de
    u=3*F('0.251')+10*F('0.0081')+2*F('0.00201')+F('0.0091')+E+19*de
    assert t<F('0.233')<F('0.2499') and u<F('0.848')<1
    assert F('0.2499')-F('0.233')>F(1,64)
    assert G<F('0.2503') and 400000**3<10**17
    assert (8**3)*(F(5,4)+eps)**2<10**3
    w=F(75,19)*F('0.2503')+F(2816,400000)+13*de
    assert w<1
    print("odd bounds",t,u)
    print("even bound",w)
    print("uniform coefficient",F(5,4)+eps)


def costs():
    # Terms below decrease with d after each division by the indicated power.
    d=2
    assert 21+F(295,d)<=169 and 18+F(306,d)<=171
    assert 104+F(12,d)<=110
    assert 7+11+2==20 and 11+4+8==23
    assert 7+648+171+16*131==2922
    assert 18590+F(2922,d**2)+F(404,d**3)+F(33,d**4)<=20000
    for d in range(2,400):
        assert sum(100+4*i for i in range(1,3*d+1))==18*d*d+306*d
        assert sum(d+100+4*i-(4 if i<=2*d else 3)
                   for i in range(1,3*d+1))==21*d*d+295*d
    print("leading costs",20,23,"overhead constants",20000,224)


def example(d,k):
    b=1000*k+1
    a=b-d+1
    g=252*k
    p=g+d
    ell=g+p
    J=8*k+3*d-1
    r=p+g-J
    assert 2*J<=g and ell+r==a-1 and ell-r==J
    h=ell+g
    v=g+2*p
    assert (a-1)*(b+1)+v-h==a*b
    assert g-23*J-13*d==68*k-82*d+23>=20000*d**4
    assert b-3*g-10*J-13*d-6==164*k-43*d+5>20000*d**4
    assert F(5,4)+F(1,4000)<1+F(g,b)<F(313,250)
    assert g-21*J-20000*d**4-13*d==84*k-76*d+21-20000*d**4>=16*k


if __name__=='__main__':
    costs()
    width()
    for d in range(2,1002):
        for k in (300*d**4,300*d**4+1,10**30*d**5): example(d,k)
    print("positive-family parameter checks",3000)
