"""Examples, growth, and a comparison with the adaptive recurrence."""
from math import comb
from fractions import Fraction as Q
from degrees import area,parameters
assert __debug__


def earlier(p):
    return 24*2**p-3*(p*p+5*p+8)


def family(L,J,near):
    a=128*L**4*J
    m=a-L
    S=a*J
    g=a-a//(2*L) if near else a//2
    b=a+g
    t=g+2*L*(L+1)
    z=a-g
    first=a*b-(m-1)*t-S
    second=t+S
    K=area(L,a,g)
    assert K==8*J
    assert first+second+(m-2)*t==a*b
    assert a*(b-t)>2*S and first>=second>t
    assert g<=m and min(t-(L+1)**2,g*t-(g+L)**2)>0
    assert Q(z*z,8)>=4*L*L*S and Q(z*z,8)-L>S
    assert Q(a*a,40*L**4)==Q(16,5)*S>S
    n=a//8
    d=4*J-2
    assert min(d,t)>0 and t%2==d%2==0
    assert 4*n<=m and t+d+4*n<=b and 2*(n+1)<=a
    assert S==2*n*d+4*n
    pad=a*(b-4*n)-m*t-4*n*d
    assert pad>=0 and t+2*n*d+4*n*(a-1)+pad==first
    if (J==1 and L>=20) or (L>=26 and J<=L):
        assert earlier(L)>a
    return a,b,first,second,t,m-2,S,n+1


def small():
    a,b,L,t=100000,187500,4,87540
    g=b-a
    scores=[]
    for K in range(1,a-L+1):
        c,C,D,T,B,A=parameters(L,K)
        d0=min(b-t,a-A(L))
        if D*K>d0:
            # For larger K, D*K increases and d0 cannot increase.
            break
        scores.append((K*(d0+1)-D*comb(K+1,2)-L*L,K))
    assert max(scores)==(2805752,56)
    # Top endpoints 2/17, 7/17, 12/17, 1 give the root cost in
    # the earlier paper's Section 7.
    old=2*c+sum(4*c+sum(row) for row in [(6,30,96),(6,50,190),(6,52,312),(8,74,502)])
    assert old==1692
    h=(b-t)//old
    assert h==59 and old+g+2*L<=a
    prev=h*(b-t+1)-old*comb(h+1,2)-L**2
    assert prev==2902843>max(scores)[0]
    print("small example indices best previous",len(scores),max(scores),prev)


if __name__=="__main__":
    assert earlier(1)==6
    running=6
    count=0
    for L in range(2,1001):
        assert earlier(L)==L*(L+1)*(L+2)+running
        assert earlier(L)==2*earlier(L-1)+3*L*(L+1)
        running+=earlier(L)
        if L>=20:
            assert earlier(L)>128*L**4 and (L+1)**5<2*L**5
        if L>=26:
            assert earlier(L)>128*L**5
        for J in sorted({1,2,L//2,L,L+1}):
            for near in (False,True):
                data=family(L,J,near)
                count+=1
    print("parameter triples",count)
    assert family(20,1,True)==(20480000,40448000,419413595665640,
                                40448840,19968840,20479978,20480000,2560001)
    for L,J,near in [(2,1,False),(20,1,True),(26,26,False),(26,26,True)]:
        print("L J near old-bound a b first second t repeats residual copies")
        print(L,J,near,earlier(L),*family(L,J,near))
    small()
