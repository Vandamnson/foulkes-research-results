"""The mixed step in independent cap weights, with power sums for the transverse alphabet."""
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
spec=spec_from_file_location("prior",Path(__file__).resolve().parents[1]/"successive-orders"/"interpolation.py")
p=module_from_spec(spec)
spec.loader.exec_module(p)
op=p.ops
one,U,V,X,Z=op.ONE,op.U,op.V,op.X,op.Z
mul,sub,add,inv,clean,scale=op.mul,op.sub,op.add,op.inv,op.clean,op.scale
power,H,shift=op.power_series,op.H,op.shift
assert __debug__

def ux(t):
    assert all(c and j for a,b,c,j,r in t)
    return {(a,b,c-1,j-1,r):u for (a,b,c,j,r),u in t.items()}

def check(q,n,m):
    op.degree,op.order=n,m+2
    op.join.cache_clear()
    p.q=op.q=q
    def trim(f):return {k:v for k,v in f.items() if sum(k[:3])<=m}
    def small(f):return {k:v for k,v in f.items() if not sum(k[:3])}
    P=power(op.log_series(),True)
    B=mul(p.specialize(P,2,-1),power(sub(one,P)))
    C=power(sub(one,B))
    EY,EX=(power(sub(one,H(i))) for i in (1,0))
    D=mul(EY,add(one,ux(sub(C,one))))
    T=mul(shift(B,1),shift(D,1))
    F=mul(shift(P,1),D)
    G2=power({(0,0,0,j,t):v*(1-q**j)*pow(q,-2*j,p.MOD)
              for (a,b,c,j,t),v in small(op.log_series()).items()},True)
    Flo=p.specialize(F,2,-1)
    assert trim(Flo)==trim(mul(shift(P,1),T))
    assert trim(shift(F,1))==trim(mul(Flo,G2))
    K=add(mul(sub(G2,one),T),p.divide_x(sub(T,D)))
    assert not op.project(trim(K))
    L=p.functional(V,mul(U,V),X)
    Llo=p.functional(V,mul(U,V),scale(X,inv(q)))
    lhs=mul(sub(one,X),sub(p.apply(Flo,Llo,True),p.apply(F,L,True)))
    rhs=mul(X,p.apply(mul(shift(P,1),K),Llo,True))
    assert trim(lhs)==trim(rhs)
    J=mul(shift(P,1),power(sub(one,P)))
    J0=small(J)
    W=sub(G2,one)
    for (a,b,c,j,t),r in H(0).items():
        if not t:continue
        l=(sum(t)+1)//2
        v=r*pow(q,-2*l,p.MOD)
        W=sub(W,{(0,0,0,l,t):v})
    assert not op.project(W)
    N=op.divdiff(sub(small(K),W))
    assert sub(small(K),W)==mul(sub(Z,one),N)
    assert not op.project(N)
    gamma=sub(one,mul(sub(one,mul(U,Z)),sub(one,mul(V,Z)),
                     power(mul(U,V,Z)),power(scale(mul(X,Z),inv(q)))))
    g={h:{(a,b,c,0,t):v for (a,b,c,j,t),v in gamma.items() if j==h} for h in range(1,m+1)}
    ratio={h:power(sub(shift(op.log_series(),h),op.log_series()),True) for h in g}
    layers={h:mul(ratio[h],power(sub(one,H(h,True)))) for h in g}
    def push(f,which):
        return trim(add(*(mul(g[h],which[h],shift(f,h)) for h in g)))
    start=trim(sub(mul(J,K),mul(sub(Z,one),J0,N)))
    pol=sub(start,push(mul(J0,N),ratio))
    total={}
    while pol:
        total=add(total,pol)
        pol=p.neg(push(mul(op.divdiff(H(0,True)),pol),layers))
    A=mul(P,power(sub(one,H(0,True))))
    assert trim(p.apply(mul(A,total),Llo))==trim(mul(EX,p.apply(mul(shift(P,1),K),Llo)))
    assert not op.project(total) and small(total)==mul(J0,W)
    print("q",q,"transverse through",n,"parameter through",m,"monomials after removal",len(total))

if __name__=="__main__":
    for q,n,m in [(2,4,3),(17,6,4),(10007,8,4)]:
        check(q,n,m)
