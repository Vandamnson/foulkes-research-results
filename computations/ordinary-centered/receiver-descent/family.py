"""Check all degree budgets and construct positive sources outside the earlier gap range."""
from math import comb
assert __debug__


def indices(L,a,g,t):
    C=L*(L+1)
    B=2*L*C
    assert L>=2 and a>=208*L and g>=1
    assert (L-1)*g+B+L*L<=a and 1<=t<a
    b=a+g
    d=b-t
    I=a-t-C+1-L
    k=I
    h=d//B
    assert 1<=k<=a-L and 1<=h<=a-L
    H1=k*I-comb(k,2)-L
    H2=h*(d+1)-B*comb(h+1,2)-L*L
    return C,B,d,k,h,H1,H2


def budgets(L,a,g,t,all_m=True):
    C,B,d,k,h,H1,H2=indices(L,a,g,t)
    n=0
    for m in (range(L+1) if all_m else (0,1,L)):
        assert d-C-g+1>=m+k
        assert k*(d-C-g+1-m)-comb(k,2)-m>=H1
        assert m*g<2*a
        if not m:
            continue
        for p in range(m,0,-1):
            s=(m-p)*(g+2*C)
            b0=(2*(m-p)+1)*C
            assert b0>=m*(m+1) and b0+C<=B
            assert s>=b0-C and a-s>=L*L
            if p>=2:
                assert s+g+p*(p+1)<=(m-p+1)*(g+2*C)<=a-L*L
                assert b0+p*(p+1)<=b0+C
            if p<m:
                K=b0-C
                assert a>=K and a-b0+1>=m
                assert b0>=K+m*(m+1) and b0>=K+p*(p+1)
                for j in range(p+1):
                    for u in range(j+1):
                        assert 0<=b0-(p-j)-u<=d
                        assert 0<=b0-(p-j) and b0+g<=a+g
                        n+=1
        assert a-B>=m and s<=a-m
        assert h*B<=d and h*(d+1)-B*comb(h+1,2)-m*m>=H2
    return n


def source(L,a,g,t,J,S):
    C,B,d,k,h,H1,H2=indices(L,a,g,t)
    b=a+g
    height=a-L
    c=S//(2*J)-2
    assert 4*J<=height and t%2==c%2==0 and c>0
    assert t+c+4*J<=b and 2*J*c+4*J==S
    first=a*b-(height-1)*t-S
    second=t+S
    pad=a*(b-4*J)-height*t-4*J*c
    assert first==t+2*J*c+pad+4*J*(a-1)
    assert first>=second and height>=3
    assert S<min(H1,H2)
    assert len({i*(a-i) for i in range(1,J+2)})==J+1
    # The bottom sum test is concave after subtracting s^2.
    for r in {1,min(g,height)}:
        assert r*t>(L+r)**2
    return (a,b,height,t,first,second,S,H1,H2,J+1)


def family(L,N):
    C=L*(L+1)
    B=2*L*C
    J=(2*L-1)*N
    g=4*B*N
    a=2*B*J
    t=g+2*C
    S=2*B*J*(J-1)
    assert L*g>a
    out=source(L,a,g,t,J,S)
    assert out[-2]-S==J*(B-4*C+2)+2*C-1-L*L
    return out


def near(N):
    a=48*N*N
    g=a-12*N
    t=g+12
    J=N
    S=24*N*N
    return source(2,a,g,t,J,S)


if __name__=="__main__":
    total=0
    for L in range(2,17):
        C=L*(L+1)
        B=2*L*C
        for g in (1,2,9,100,1000,10000):
            a=max(208*L,(L-1)*g+B+L*L,2*C+2*B)
            total+=budgets(L,a,g,g+2*C)
    print("intermediate degrees",total)
    for L in range(2,30):
        for N in range(3,65):
            family(L,N)
    print("two-parameter family",28*62)
    print("L N a b height t first second residual thresholds copies")
    for L,N in [(2,3),(2,6),(3,3),(4,5),(7,7),(20,20)]:
        print(L,N,*family(L,N))
    for N in range(6,201):
        near(N)
    print("approach to b=2a",195)
    for N in (6,10,20,200):
        print(2,N,*near(N))
