"""Degree verification for (10)--(18) and the two prefix thresholds of (3)."""
from math import comb
from collections import Counter
from fractions import Fraction as Q
assert __debug__


def parameters(L,K):
    c=L*(L+1)
    C=c+L
    D=c+C
    T=D*(K-1)
    B=2*T+C
    A=lambda p:p+comb(p+1,2)*B
    return c,C,D,T,B,A


def visit(L,K,p,a,g,f,s,counts,recurse):
    c,C,D,T,B,A=parameters(L,K)
    r=g-f
    b=a+g
    assert 0<=f<=g<a and 1<=p<=L and s+A(p)<=A(L)
    assert a>=A(L)+D*K and (s>=T or (s==0 and r==0))
    assert a-p>=K and a-s-L-T>=c
    assert s+L+T+g+c+T==s+g+B<=b
    counts["stages"]+=1
    if recurse or f<=8:
        qs=range(1,f+1)
    else:
        qs=sorted(q for q in {1,2,p,f-1,f,g-p,g-L,g-L-1,g-L+1} if 1<=q<=f)
    for q in qs:
        counts["rounds"]+=1
        rp=g-q
        sigma=s+rp+B
        assert rp>=r and sigma+1==s+B+g-(q-1)
        assert B+rp-r>=B>=T
        assert C+p<=D and C-L==c
        assert a-s-B-L>=C-L
        assert sigma+L+q==s+B+L+g<=b
        assert b-sigma>=a-A(L)
        assert b-sigma-L-q+1>=p
        S=1
        for j in range(p-1,-1,-1):
            low_fixed=max(0,rp-p)
            assert rp<=low_fixed+L and a-p+low_fixed>=sigma+S+T
            assert S==1+(p-1-j)*B
            assert s+B+S<=A(L)
            assert s+B+S+L<=a
            if j==0:
                assert b-sigma-C>=0 and C*(K-1)<=T
                break
            sp=s+B+S
            assert sp>=T and sp+A(j)<=s+A(p)
            assert b-sigma-C-(q-1)==a-s-B-C+1>=p
            for h in range(j+1):
                assert h*(j+1)<=c
                assert C+h-j+(j+q-h)==C+q<=b-sigma
                assert b-sigma-C+j-h-(j+q-h-1)==a-s-B-C+1>=p
                for v in range(h+1):
                    assert 0<=C+h-j-v<=D*K
                    counts["protected"]+=1
            assert sp+rp+B==sigma+S+B<=b
            counts["returns"]+=1
            if recurse:
                visit(L,K,j,a,g,q,sp,counts,True)
            S+=B
    if recurse and f:
        assert sigma==s+r+B


def area(L,a,g):
    K=a//(16*L**4)
    c,C,D,T,B,A=parameters(L,K)
    t=g+2*c
    z=a-g
    I=a-t-c+1-L
    d0=min(a+g-t,a-A(L))
    assert a>=16*L**3*(4*L+1) and z>=2*(3*c+L)
    assert 1<=t<a and 1<=g<a and L+g<=a
    assert min(t-(L+1)**2,g*t-(L+g)**2)>0
    assert Q(a,20*L**4)<=K<=a-L
    assert 7*L**2>=2*D and B<=7*K*L**2 and A(L)<=6*K*L**4
    assert D*K<=Q(a,16) and Q(5*a,8)<=d0 and D*K<=d0
    assert K*(d0+1)-D*comb(K+1,2)-L**2>=Q(K*a,2)>=Q(a*a,40*L**4)
    assert 1<=I<=a-L and 2*I>=z and I*I-comb(I,2)>=Q(z*z,8)
    assert a+g-t-c-g+1==I+L and L*B<=a
    return K


if __name__=="__main__":
    trace=Counter()
    for L in range(2,7):
        for K in (1,2,7):
            c,C,D,T,B,A=parameters(L,K)
            a=max(A(L)+D*K,16*L**3*(4*L+1))
            for g in (1,3,7):
                visit(L,K,L,a,g,g,0,trace,True)
                trace["roots"]+=1
    print("complete trees",sorted(trace.items()))
    assert trace["returns"]+trace["roots"]==trace["stages"]
    bounds=Counter()
    for L in range(2,22):
        for K in (1,4,64,999):
            c,C,D,T,B,A=parameters(L,K)
            a=max(A(L)+D*K,16*L**3*(4*L+1))
            if a==A(L)+D*K:
                bounds["degree equalities"]+=1
            for g in (1,a//2,a-1):
                for p in range(1,L+1):
                    s=A(L)-A(p)
                    visit(L,K,p,a,g,g,s,bounds,False)
                    if s>=T:
                        visit(L,K,p,a,g,g//2,s,bounds,False)
    print("boundary settings",sorted(bounds.items()))
    total=0
    for L in range(2,151):
        base=16*L**3*(4*L+1)
        for a in [base,base+1,80*L**4-1,80*L**4,128*L**4,128*L**5]:
            for g in [1,a//4,a//2,a-2*(3*L*(L+1)+L)]:
                area(L,a,g)
                total+=1
    print("area settings",total)
