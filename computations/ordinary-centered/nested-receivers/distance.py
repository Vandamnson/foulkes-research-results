"""Uniform area bound, exact rounding, and families at fixed distance from b=2a."""
from fractions import Fraction as Q
from budget import constants,bound
assert __debug__


def minimum(L):
    C,N,D=constants(L)
    return max(16*L**3*(4*L+1),2*L*(N[L]+3*L),4*D)


def test(a,L,z):
    C,N,D=constants(L)
    assert a>=minimum(L) and 2*(3*C+L)<=z<a
    g=a-z
    t=g+2*C
    T,I,d,k,h,A,B=bound(L,a,g,t)
    assert k==I and h==d//D and D==T
    assert 2*I>=z and A>=Q(z*z,8)-L
    r=d-h*D
    assert 2*D*(B+L*L)==d*(d-D)+2*h*D+r*(D-r)
    assert 8*d>=7*a and 2*d*(d-D)>=a*a
    assert B>=Q(a*a,4*D)-L*L
    assert min(t-(L+1)**2,g*t-(L+g)**2)>0
    return A,B


def family(L,a):
    C,N,D=constants(L)
    z=2*(3*C+L)
    J=(z*z-8*L-8)//64
    S=8*J
    t=a-z+2*C
    b=2*a-z
    H=a-L
    A,B=test(a,L,z)
    first=a*b-(H-1)*t-S
    second=t+S
    assert first>=second>t>0 and first+second+(H-2)*t==a*b
    assert S<min(A,B,Q(z*z,8)-L,Q(a*a,4*D)-L**2)
    assert t%2==0 and 4*J<=H and t+2+4*J<=b and J+1<=a//2
    assert S==2*J*2+4*J
    if L==4:
        assert (first,second,t,J+1)==(a*a-35*a-2480,a+1952,a-88,256)
        assert A==2141 and S==2040
    return a,b,z,S,A,B,J+1


if __name__=="__main__":
    count=0
    for L in range(2,35):
        C,N,D=constants(L)
        base=minimum(L)
        for d in (0,1,5,9,D-1,D,D+1):
            a=base+d
            for z in (2*(3*C+L),a//4,a//2,a-1):
                test(a,L,z)
                count+=1
    print("uniform bound checks",count)
    for i in range(1000):
        family(4,100000+2*i)
    for L in range(4,45):
        a=2*minimum(L)
        family(L,a)
    print("fixed distance examples",1041)
    print("a b distance residual first_threshold second_threshold source_bound")
    for L,a in [(4,100000),(4,1000000),(5,2*minimum(5)),(7,2*minimum(7))]:
        print(*family(L,a))
