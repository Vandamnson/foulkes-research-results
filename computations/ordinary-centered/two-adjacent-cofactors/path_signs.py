"""Check the two-edge identity using generic alternating powers."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"adjacent-cofactors"))
from minor_signs import combine, normalize, E, swap, minor

def test(n,h,p):
    u=n
    old=tuple(range(n))
    F={tuple(tuple([0]+[n*int(i==j) for j in range(n+1)]) for i in old):1}
    def omit(*indices):return tuple(j for j in old if j not in indices)
    def D(f,*skip):
        for j in omit(*skip):
            f=E(u,j,f)
        return f
    def P(i,f):return minor(omit(i),(-1)**i,f)
    def edge(i,j,f):
        return minor(tuple(u if x==j else x for x in omit(i)),(-1)**i,f)
    B=combine((1,D(F)),*((1,swap(u,i,D(F,i))) for i in old))
    H=P(h,P(h,F))
    L=D(H,h,p)
    K=P(p,P(h,F))
    Z=D(K,h,p)
    Bd=combine((1,Z),*((1,swap(u,i,D(K,i,h,p))) for i in omit(h,p)))
    vv=E(u,p,Z)
    yy=P(h,edge(h,p,B))
    rr=combine((1,E(u,h,L)),(-1,vv),(-1,swap(u,h,vv)),(-1,swap(u,p,Bd)))
    assert normalize(yy)==normalize(rr), (n,h,p)
    assert normalize(swap(h,p,Bd))==normalize(combine((-1,Bd)))
    # Compare the coefficient of the unswapped term separately.
    assert normalize(P(h,edge(h,p,D(F))))==normalize(combine((1,E(u,h,L)),(-1,vv)))

for n in range(5,10):
    for h in range(n):
        for p in range(n):
            if p!=h:test(n,h,p)
    print("two-edge checks n",n,"ordered pairs",n*(n-1))
