"""Shape estimates and positive source families using exact arithmetic."""
from fractions import Fraction as Q
from math import comb, isqrt
from recursion import params
from selection import cost
assert __debug__


def area(a,L,g):
    assert 16*L*L<=a and 1<=g<a
    z = a-g
    K = max(a//(16*L**3),isqrt(a)//(4*L))
    c,C,D,T,B,A = params(L,K)
    t = g+2*c
    I = a-t-c+1-L
    assert z>=2*(3*c+L) and 1<=t<a
    assert L+g<a and min(t-(L+1)**2,g*t-(L+g)**2)>0
    assert 1<=I<=a-L and Q(z*z,8)<I*I-comb(I,2)
    u = min(K,L)
    assert 1<=K<=a-L and 16*u*K*L*L<=a
    assert (K*8*L)**2>=a and K*32*L**3>=a
    H = max(2*c,A)
    if K>=2:
        assert A>=2*c and B+1<=Q(7*K*4-19,4)*L*L
    assert H+D*K<=a
    assert H+Q(D*(K+1),2)+Q(L*L,K)<=8*u*K*L*L
    threshold = K*(a-H+1)-D*comb(K+1,2)-L*L
    assert threshold>=Q(K*a,2)+K and Q(K*a,2)>=Q(a*a,64*L**3)
    assert (16*L*threshold)**2>=a**3
    return K,threshold


def shape(a,g,m,t,S,n,d):
    b = a+g
    first = a*b-(m-1)*t-S
    second = t+S
    assert first>=second>=t>0 and 2<=m<=a
    assert 4*n<=m and t+d+4*n<=b and t%2==d%2==0
    assert S==4*n+2*n*d and 2*(n+1)<=a
    pad = a*(b-4*n)-m*t-4*n*d
    assert pad>=0 and first==t+2*n*d+4*n*(a-1)+pad
    return a,b,first,second,t,m-2,n+1


def direct(u, fixed):
    if fixed:
        a = 16*u*u
        n = u
        m = 5*a//8+4*n
        t = a-4*n
        g,L = 1,a//2-1
        assert (a+1)<2*(a-L+1)
        assert a-m==3*a//8-4*u
    else:
        a = 64*u*u
        n = a//16
        m = a-u
        t = 3*a//4
        g,L = a//2,2*u
        assert 16*g*L*L<=a*a
    assert t+4*n==a and L+g<a and a-m<L+1
    for l in {L+1,L+g}:
        tail = (l-(a-m))*t
        assert tail>cost(g,l)
        if not fixed:
            assert tail>l*l
    return shape(a,g,m,t,4*n,n,0)


def wide(L,J,near):
    a = 256*L*L*J*J
    m = a-L
    S = a*J
    z = a//(4*J) if near else a//2
    g = a-z
    t = g+2*L*(L+1)
    K,H = area(a,L,g)
    assert J<=L and K>=4*J and t+S>a
    assert S<Q(z*z,8)-L and H>2*S
    assert a**3==(16*L*S)**2
    if 2*J<=L:
        assert 16*L**3*(4*L+1)>a
    return shape(a,g,m,t,S,a//8,4*J-2)


if __name__=="__main__":
    n = 0
    for L in range(2,301):
        for idx in sorted({1,2,3,L,L+1,2*L,99}):
            for a0 in {16*idx*idx*L*L,16*idx*L**3}:
                for a in (a0-1,a0,a0+1):
                    if a<16*L*L:
                        continue
                    gmax = a-2*(3*L*(L+1)+L)
                    for g in {1,a//4,gmax}:
                        area(a,L,g)
                        n += 1
    print("area estimates",n)
    count = 0
    for u in range(1,1001):
        for fixed in (True,False):
            direct(u,fixed)
            count += 1
    print("direct families",count)
    count = 0
    for L in range(2,1001):
        for J in sorted({1,L//2,L}):
            for near in (True,False):
                wide(L,J,near)
                count += 1
    print("wide families",count)
    print("a b first second t repeats lower-bound")
    for v in (direct(4,True),direct(4,False),wide(4,1,False),wide(4,2,True)):
        print(*v)
