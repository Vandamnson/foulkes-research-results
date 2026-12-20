"""Families outside the previous finite range, with arbitrary deficit and gap parameter."""
from fractions import Fraction as Q
from math import comb
from budget import bound,constants,ceil
assert __debug__


def family(L,J,K):
    C,N,D=constants(L)
    a=32*L*D*J*K
    g=a-16*D*J
    b=a+g
    t=g+2*C
    H=a-L
    S=2*D*J*(J-1)
    first=a*b-(H-1)*t-S
    second=t+S
    assert g*2*L*K==a*(2*L*K-1)
    assert L*g>3*a
    assert g*L*(L-2)>a*(2*L-2)
    assert (L-1)*ceil(g,L)+ceil(g,2*L)+2*L+N[L]<=a
    assert (L-1)*ceil(g,L)+ceil(g,2*L)+2*L<=Q(2*L-1,2*L)*g+3*L
    D0,I,d,k,h,U,V=bound(L,a,g,t)
    assert D0==D and I>=12*D*J and k==I and U>S
    assert h>=2*J and V>=2*J*(d+1)-D*comb(2*J+1,2)-L*L>S
    assert min(t-(L+1)**2,t*g-(L+g)**2)>0
    assert first>=second>t and first+second+(H-2)*t==a*b
    c=D*(J-1)-2
    assert 4*J<=H and 0<c and t%2==c%2==0
    assert 2*J*c+4*J==S and t+c+4*J<=b
    pad=a*(b-4*J)-H*t-4*J*c
    assert first==t+2*J*c+pad+4*J*(a-1)
    assert J+1<=a//2
    assert Q(S,a*a)==Q(J-1,512*L*L*D*J*K*K)
    return a,b,H,first,second,t,S,U,V,J+1


if __name__=="__main__":
    cases=0
    for L in range(4,33):
        for J in range(2,64):
            for K in sorted({1,2,L,J}):
                family(L,J,K)
                cases+=1
    print("distinct parameter triples",cases)
    L,J,a,g,S=4,4,100000,87500,400000
    b=a+g
    t=g+40
    H=a-L
    first=a*b-(H-1)*t-S
    c=S//(2*J)-2
    result=bound(L,a,g,t)
    assert min(result[-2:])>S and first>t+S
    assert c%2==0 and t%2==0 and c>0 and t+c+4*J<=b
    assert min(t-(L+1)**2,t*g-(L+g)**2)>0
    print("example a b height first second t S D I d k h thresholds copies")
    print(a,b,H,first,t+S,t,S,*result,J+1)
    print("L J K a b height first second t residual thresholds copies")
    for args in [(4,2,1),(4,10,1),(5,3,3),(6,5,5),(8,8,1)]:
        print(*args,*family(*args))
