"""Exercise the pivot switch on actual polynomial relations with missing sites."""
from sympy import Matrix,cancel,zeros
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"repeated-parts"))
from pivots import z,order
assert __debug__


def test(p,r):
    l=p-r
    b=2*p+2
    anchors=list(range(p-1))
    sites=list(range(p-1,b))
    J=anchors[:l]
    P=sites[:p]
    Y=P[:r]+J
    C=Matrix(p,b,lambda i,j:(j+2)**i*(z if i<r and j in J else 1))
    # At n=b-p+1 active columns set Z_i = [anchors,i] X_i. The sum
    # vanishes on incidence. Newton's e_{n+1} with p_1 omitted has no
    # degree-one sites. Its restricted gradient in Z is -prod Z_i.
    n=len(sites)
    # Check this identity modulo sum Z_i with an exact specialization
    # by arithmetic in dual numbers at a centered point.
    point=list(range(1,n))+[-n*(n-1)//2]
    def compute(v):
        w=[(1,0)]
        for k in range(1,n+2):
            s=t=0
            for j in range(2,k+1):
                a,b=w[k-j]
                d=(-1)**(j-1)
                h=sum(x**j for x in v)
                s+=d*a*h
                t+=d*(b*h+a*j*v[0]**(j-1))
            assert s%k==t%k==0
            w.append((s//k,t//k))
        return w[-1]
    for i in range(n):
        assert compute(point[i:]+point[:i])==(0,-prod(point))
    # Every component has X degree n+1. A product of first-row fillers
    # on the active sites to exponent n+1 makes the site difference n+1.
    # This tests the local algebra, independently of the global width.
    D=[C[:,anchors+[j]].det(method='domain-ge') for j in sites]
    assert all(d and order(d)==0 for d in D)
    def frame(P):
        free=[j for j in range(b) if j not in P]
        mat=C[:,P]
        assert mat.det(method='domain-ge').subs(z,0)
        T=zeros(b,b-p)
        for k,i in enumerate(free): T[i,k]=1
        R=(-mat.inv(method="DM")*C[:,free]).applyfunc(cancel)
        for k,i in enumerate(P): T[i,:]=R[k,:]
        assert (C*T).applyfunc(cancel)==zeros(p,b-p)
        return T,free
    A,F=frame(P)
    B,G=frame(Y)
    # Killing every free anchor still leaves all active X_i nonzero as
    # linear forms. Thus some gradient monomial misses exactly p-1 columns.
    assert all(any(A[i,u] for u,j in enumerate(F) if j not in anchors) for i in sites)
    assert (A*B[F,:]-B).applyfunc(cancel)==zeros(b,b-p)
    assert (B*A[G,:]-A).applyfunc(cancel)==zeros(b,b-p)
    Q=(C[:,Y].inv(method='DM')*C[:,P]).applyfunc(cancel)
    assert all(order(a)>=0 for a in Q if a)
    cofactor=Matrix([(-1)**(j+p-1)*C[[i for i in range(p) if i!=j],anchors].det(
        method='domain-ge') for j in range(p)])
    R=(cofactor.T*C).applyfunc(cancel)
    assert all(a.expand()==0 for a in R[:,anchors])
    assert all((a-b).expand()==0 for a,b in zip(R[:,sites],D))
    assert (R[:,Y]*Q-R[:,P]).applyfunc(cancel)==zeros(1,p)
    def val(T,cols):
        return sum(order(d) for d in D)+sum(min(order(x) for x in T[j,:] if x)
               for j in sites)+min(order(x) for x in R[:,cols] if x)
    a,b=val(A,P),val(B,Y)
    assert b<=a<=(n+1)*l-max(l-r,0)
    # Also multiply by the first core row on all sites to power two.
    # This raises the site difference by two. The additional factor
    # survives in both frames and gives a nonzero order at the switch.
    extra=order(prod(C[0,j]**2 for j in range(C.cols)))
    assert extra==2*l and b+extra<=a+extra<=(n+3)*l-max(l-r,0)
    print("p r",p,r,"missing",p-1,"swapped",l,"orders",a,b,"with filler",a+extra,b+extra)


if __name__=="__main__":
    for data in ((3,2),(4,2),(5,2),(6,2),(6,3)): test(*data)
