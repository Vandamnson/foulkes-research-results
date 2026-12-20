"""Check the degree accounting for free and fixed tests and all rounds."""
from math import comb
from fractions import Fraction as Q
assert __debug__


def ceil(n,d):
    return (n+d-1)//d


def data(L,a,g,q,n,u,t):
    C=L*(L+1)
    R=1+ceil(q,u)
    D=2*C+n*(3*L*C+2*R)
    r=g-q
    d=a+g-t
    I=a-t-C+1-L
    A=d-L*(D+r)
    assert L>=3 and a>=684*L and 0<g and L*g<=3*a
    assert 0<=q<=g and n>=1 and u>=1 and 1<=t<a
    assert ceil(q,n)+(L-2)*q+D+max(2*L,u+1)<=a
    assert I>=1 and A>=D
    k=min(I,a-L)
    h=min(A//D,a-L)
    return C,R,D,d,I,A,k,h,k*I-comb(k,2)-L,h*(A+1)-D*comb(h+1,2)


def trace(L,a,g,q,n,u,t):
    C,R,D,d,I,A,k,h,H1,H2=data(L,a,g,q,n,u,t)
    assert C+g<=d and a>=D+2*L
    assert Q(1,6)+Q(36*L,a-36*L)<=Q(2,9)
    counts=[0,0,0,0]
    for m in range(L+1):
        assert d-C-g+1>=m+k
        assert k*(d-C-g+1-m)-comb(k,2)-m>=H1
        assert d-m*(D+g-q)>=h*D
        assert h*(d+1-m*(D+g-q))-D*comb(h+1,2)>=H2
        if m<2:
            continue
        assert a>=m*m and 2*C<=d
        B=2*C
        old=0
        for i in range(1,n+1):
            f=q*i//n
            r=g-f
            e=f-old
            assert 0<=e<=ceil(q,n)
            assert g-old+B==r+B+e
            E=B
            S=B+e
            for p in range(m-1,0,-1):
                K=E+C
                beta=K+C
                s=S+C
                assert E<=S and a-m>=s and a-s>=max(2*m,u+1)
                assert beta+g<=a+g and beta<=d
                assert min(a-m,s)+max(0,r-m)>=r+S
                assert min(a-m,K)+max(0,r-m)>=r+E
                assert K+C>=E+m*(m+1) and C>=p*(p+1)
                for j in range(p+1):
                    for z in range(j+1):
                        # z protected projections already came from U.
                        assert 0<=beta+j-p-z<=d
                        assert 0<=beta+r+j-p<=a+g
                        assert beta+r+j-p+(p+f-j)==beta+g
                        assert a+g-beta-r+p-j-(p+f-j-1)>=m
                        counts[0]+=1
                if p>1:
                    assert beta+C<=d and beta+C+r<=a+g
                    assert a-s>=2*C>=p*(p+1)
                    E+=3*C
                    S+=f+3*C
                    assert E==beta+C and r+S>=s+g+p*(p+1)
                    counts[1]+=1
            assert s==B+e+(m-2)*(3*C+f)+C
            assert s+2*C<=D+ceil(q,n)+(L-2)*q
            # Base test with one free letter in z. Extend until w^(s+r).
            ell=1
            wt=beta
            rounds=0
            while ell<a-s+f:
                j=min(f,ell-1)
                assert a-1+g-j>=a+g-ell
                wt+=2
                ell=a-s+j
                assert wt<=d and wt+r<=a+g
                rounds+=1
                counts[2]+=1
            assert ell==a-s+f and rounds==1+ceil(f,a-s-1)<=R
            assert min(wt+C,a-m)+max(0,r-m)>=r+wt
            assert a-m+max(0,r-m)>=s+r
            assert a+g-wt-C-r-(f-1)>=m
            B+=3*L*C+2*R
            assert wt+C<=B<=D and B+r<=a+g
            old=f
            counts[3]+=1
        assert old==q and B==D
    return counts


if __name__=="__main__":
    out=[0]*4
    jobs=0
    for L in range(3,13):
        C=L*(L+1)
        for n in (1,2,3,5,8):
            for q,g,u in [(0,17,1),(1,2,2),(7,7,1),(57,70,9),(340,630,200),
                          (700,920,23),(5000,6213,130),(8001,8402,2010)]:
                D=2*C+n*(3*L*C+2*(1+ceil(q,u)))
                a=max(684*L,ceil(L*g,3),D+ceil(q,n)+(L-2)*q+max(2*L,u+1),
                      L*(D+g-q)+D+2*C,g+3*C+L)
                for t in {g+2*C,1,min(a-C-L,a+g-L*(D+g-q)-D)}:
                    out=[v+w for v,w in zip(out,trace(L,a,g,q,n,u,t))]
                    jobs+=1
    print("sets of parameters",jobs)
    print("projection degrees, list steps, recovery steps, rounds",*out)
