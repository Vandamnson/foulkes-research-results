"""Check every call and return of the recursive degree argument using integer arithmetic."""
from collections import Counter
from math import comb
from fractions import Fraction as Q
assert __debug__


def ceil(n,d):
    return (n+d-1)//d


def constants(L):
    C=L*(L+1)
    N=[0,4*L+2]
    for p in range(2,L+1):
        N.append(C+L*(C+sum(2*C+N[j] for j in range(1,p))))
        if p>2:
            assert N[p]==(1+L)*N[p-1]+2*L*C
    return C,N,C+N[L]


def bound(L,a,g,t):
    C,N,D=constants(L)
    step=ceil(g,L)
    u=ceil(g,2*L)
    assert L>=2 and a>=16*L**3*(4*L+1) and 1<=g<a
    assert a>=N[L]+(L-1)*step+u+2*L
    assert 1<=t<a
    d=a+g-t
    I=a-t-C+1-L
    assert d>=D and I>=1 and C+g<=d
    k=min(I,a-L)
    h=min(d//D,a-L)
    H1=k*I-comb(k,2)-L
    H2=h*(d+1)-D*comb(h+1,2)-L**2
    for m in range(L+1):
        assert d-C-g+1>=k+m
        assert k*(d-C-g+1-m)-comb(k,2)-m>=H1
        assert h*(d+1)-D*comb(h+1,2)-m*m>=H2
        if m:
            assert C+N[m]<=D<=d
    return D,I,d,k,h,H1,H2


def audit(L,a,g,p0,f0,s0,slacks,hist):
    C,N,D=constants(L)
    b=a+g
    step=ceil(g,L)
    u=ceil(g,2*L)
    # Each pair stores the existing exponent and the capacity of a group
    # of outside slots. Only their differences enter the budget.
    def visit(p,f,s,outside):
        hist['calls']+=1
        r=g-f
        assert 1<=p<=L and 0<=f<=g
        assert a-s>=N[p]+(p-1)*step+u+2*L
        assert all(e>=C and cap-e>=N[p] for e,cap in outside)
        assert a>=s+N[p]
        if p==1:
            e=1
            k=0
            while e<a-s+f:
                j=min(f,e-1)
                assert b-1-j>=b-e
                e=a-s+j
                k+=2
                hist['growth']+=1
            assert e==a-s+f and k==2*(1+ceil(f,a-s-1))<=N[1]
            return
        assert C<=a-s and g+s+C<=b
        E=C
        old=0
        for i in range(1,L+1):
            q=i*f//L
            fixed=g-q
            shift=q-old
            assert 0<=shift<=step
            assert s+g-old+E==s+fixed+E+shift
            for j in range(p-1,0,-1):
                K=E+C
                v=s+K+shift
                assert a-p>=v
                assert s+K+max(0,fixed-p)>=s+fixed+E
                assert v+max(0,fixed-p)>=s+fixed+E+shift
                e_new=s+K+C+fixed
                assert b-e_new>=N[j]
                assert K+N[j]<=N[p]
                assert a-v>=N[j]+(j-1)*step+u+2*L
                assert p*(p+1)<=C
                for c in range(j+1):
                    assert e_new+c-j>=0
                    assert e_new+c-j+(j+q-c)==s+K+C+g<=b
                    assert b-e_new+j-c-(j+q-c-1)==a-s-K-C+1>=p
                    for l in range(c+1):
                        assert all(0<=e+K+c-j-l<=cap-N[j] for e,cap in outside)
                        hist['projections']+=1
                new=tuple((e+K,cap) for e,cap in outside)+((e_new,b),)
                visit(j,q,v,new)
                E+=2*C+N[j]
                assert all(ne+N[j]<=e+E<=cap for (e,cap),(ne,_) in zip(outside,new))
                assert e_new+N[j]==s+fixed+E
                assert v+fixed+N[j]<=s+fixed+E+shift<=b
                hist['returns']+=1
            K=E+C
            assert a-p>=s+K+shift
            assert a-p+max(0,fixed-p)>=s+fixed+E+shift
            assert s+K+max(0,fixed-p)>=s+fixed+E
            assert b-s-K-fixed-(q-1)==a-s-K+1>=p
            E=K
            old=q
            hist['rounds']+=1
        assert E==N[p] and old==f
    visit(p0,f0,s0,slacks)


if __name__=="__main__":
    hist=Counter()
    for L in range(2,6):
        C,N,D=constants(L)
        a=max(16*L**3*(4*L+1),4*L*D)
        for g in sorted({1,L-1,L,L+1,a//3,2*a//3,a-1}):
            lim=N[L]+(L-1)*ceil(g,L)+ceil(g,2*L)+2*L
            assert lim<a
            # Local hypotheses, including some at the exact degree boundary.
            for s,f in [(0,g),(a-lim,g//2),(a-lim,0)]:
                audit(L,a,g,L,f,s,((C,D),(C+3,D+4),(C+9,D+9)),hist)
                hist['roots']+=1
        print("L N D",L,N[1:],D,"cumulative calls",hist['calls'],flush=True)
    print("total",*sorted(hist.items()))
    n=0
    for L in range(2,60):
        C,N,D=constants(L)
        for j in range(1,200):
            a=100*L*D+j
            g=a*j//200
            assert (L-1)*ceil(g,L)+ceil(g,2*L)+2*L+N[L]<=a
            t=g+2*C
            _,I,d,k,h,H1,H2=bound(L,a,g,t)
            assert k==I and h==d//D and min(H1,H2)>0
            assert (L-1)*Q(1,L)+Q(1,2*L)==1-Q(1,2*L)
            n+=1
    print("finite parameter tests",n)
