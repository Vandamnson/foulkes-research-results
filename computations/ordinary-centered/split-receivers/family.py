"""Two families beyond the previous fixed-gap ratio and a finite three-row-deficit example."""
from fractions import Fraction as Q
from math import comb,ceil
from degrees import data,trace
assert __debug__


def check(L,a,g,q,n,u,J,S):
    t=g+2*L*(L+1)
    C,R,D,d,I,A,k,h,P,H=data(L,a,g,q,n,u,t)
    assert L>=3 and S<min(P,H)
    assert (L-1)*g>a
    b=a+g
    ht=a-L
    first=a*b-(ht-1)*t-S
    second=t+S
    assert first>=second>=t and ht>=4*J
    c=S//(2*J)-2
    assert 2*J*c+4*J==S and c>=2 and c%2==t%2==0
    assert t+c+4*J<=b
    pad=a*(b-4*J)-ht*t-4*J*c
    assert first==t+2*J*c+pad+4*J*(a-1)
    assert J+1<=a//2
    for j in (1,min(g,ht)):
        assert t*j>(L+j)**2
    return a,b,ht,first,second,t,D,S,k,h,P,H,J+1


def family(L,N):
    L0=L-2
    C=L*(L+1)
    eta=Q(1,2) if L==3 else Q(1,L0)-Q(1,4*L)
    ratio=eta+Q(3,4*L)
    n=8
    R=1+ceil(eta*32)
    D=2*C+n*(3*L*C+2*R)
    J=L*L0*N
    a=32*D*J
    g=int(a*ratio)
    q=int(a*eta)
    u=a//32
    assert q==a*eta and g==a*ratio and q%n==0 and q*2<=a
    assert (L-2)*q<=7*a//8 and u>D+1
    assert L*(g-q)*4==3*a and g*4<=3*a
    S=2*D*J*(J-1)
    out=check(L,a,g,q,n,u,J,S)
    assert out[6]==D and out[8]*5>=a
    assert out[9]>=2*J and 2*J*(8*D*J-L*D-2*C+1)-D*comb(2*J+1,2)>S
    return out


def approaches_two(N):
    # Here the number of rounds and D both grow.
    L=3
    C=12
    n=4*N
    R=1+4*(N-1)
    D=2*C+n*(3*L*C+2*R)
    J=N
    a=32*N*D*J
    g=a-a//N
    q=g
    u=a//(4*N)
    S=2*D*J*(J-1)
    out=check(L,a,g,q,n,u,J,S)
    assert out[6]==D and out[8]>=a//(2*N)
    assert out[9]>=2*J
    return out


if __name__=="__main__":
    print("a b height first second t D S k h thresholds source_bound")
    print(*check(3,6912,4608,3456,2,864,12,12000))
    trace(3,6912,4608,3456,2,864,4632)
    for L in range(3,33):
        for N in range(1,81):
            family(L,N)
    print("family examples",30*80)
    for L,N in [(3,1),(4,2),(5,3),(10,5),(20,12)]:
        print(*family(L,N))
    for N in range(3,201):
        approaches_two(N)
    print("approaching two",198)
    for N in (3,6,15,100):
        print(*approaches_two(N))
