"""Polynomial identity checks, keeping U,V,x and all transverse power sums independent."""
from collections import defaultdict
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1] / "linear-area"
sys.path.insert(0, str(base))
spec = spec_from_file_location("ops",base/"interpolation.py")
ops = module_from_spec(spec)
spec.loader.exec_module(ops)
ONE, U, V, X, Z = ops.ONE, ops.U, ops.V, ops.X, ops.Z
mul, sub, add, neg = ops.mul, ops.sub, ops.add, lambda x: ops.scale(x,-1)
scale, inv, power, shift = ops.scale, ops.inv, ops.power_series, ops.shift
H, project, clean, MOD = ops.H, ops.project, ops.clean, ops.MOD
assert __debug__

def specialize(f,i,k):
    return clean({key:m*pow(q,k*key[i],MOD) for key,m in f.items()})

def divide_x(f):
    assert all(k[2] for k in f)
    return {(a,b,c-1,j,r):m for (a,b,c,j,r),m in f.items()}

def crop(f):
    return {k:m for k,m in f.items() if sum(k[:3])<ops.order}

def without_x(f):
    return {k:m for k,m in f.items() if not k[2]}

def apply(f,G,keep=False):
    out = defaultdict(int)
    for (a,b,c,j,t),m in f.items():
        assert j<=sum(t), (a,b,c,j,t)
        for (u,v,w,_,_),n in G[j].items():
            if a+b+c+u+v+w<=ops.order:
                out[a+u,b+v,c+w,j if keep else 0,t]+=m*n
    return clean(out)

def functional(v,w,y):
    g = [ONE]
    for j in range(ops.degree):
        f = pow(q,-j,MOD)
        g.append(mul(g[-1],sub(ONE,scale(U,f)),sub(ONE,scale(v,f)),
                     power(scale(w,f)),power(scale(y,f))))
    return g

def sum_z(f):
    out = defaultdict(int)
    for (a,b,c,j,t),m in f.items():
        out[a,b,c,0,t]+=m
    return clean(out)

def check(value,n,m):
    global q
    q = ops.q = value
    ops.degree, ops.order = n,m
    ops.join.cache_clear()
    logp = ops.log_series()
    P = power(logp,True)
    Plo = specialize(P,2,-1)
    Psh = shift(P,1)
    B = mul(Plo,power(sub(ONE,P)))
    A = mul(P,power(sub(ONE,H(0,True))))
    E = power(ops.log_series(True),True)
    HY = H(1,True)
    EX,EY = (power(sub(ONE,H(i))) for i in (0,1))
    assert Psh==mul(Plo,HY,E)
    R = mul(neg(divide_x(sub(mul(sub(ONE,mul(X,Z)),B),ONE))),EY)
    # Here R includes its first z. The top parameter degree can be lost to x-division.
    D = add(mul(sub(E,ONE),B),sub(mul(Z,B),R))
    N = sub(mul(ops.divdiff(HY),R),mul(sub(HY,ONE),B))
    C = add(sub(mul(HY,E,B),B),divide_x(sub(B,ONE)))
    assert crop(C)==crop(add(mul(HY,D),mul(sub(Z,ONE),N)))
    assert not project(crop(D)) and not project(crop(N)) and not project(crop(C))
    assert without_x(crop(D))==sub(E,ONE)

    V1, W, W1, Y = scale(V,inv(q)),mul(U,V),scale(mul(U,V),inv(q)),scale(X,inv(q))
    L, L0, L1, Lm = [functional(*args) for args in
                     [(V,W,X),(V,W,Y),(V,W1,Y),(V1,W1,Y)]]
    # Check both finite differences before summing over the z degrees.
    lhs = mul(sub(ONE,X),sub(apply(Plo,L0,True),apply(P,L,True)))
    assert lhs == mul(X,apply(mul(P,C),L0,True))
    raw = mul(P,C)
    lhs = sub(mul(sub(ONE,W),apply(raw,L0,True)),
              mul(sub(ONE,V),apply(raw,Lm,True)))
    assert lhs == mul(V,sub(ONE,U),apply(shift(raw,1),L1,True))

    # At x=0 rewrite the signed z powers in the bulk term.
    s0 = without_x(shift(C,1))
    main = mul(H(2,True),sub(shift(E,1),ONE))
    for j in range(2,n+1):
        row = {k:c for k,c in H(2).items() if sum(k[-1])==j}
        main = add(main,mul(Z,scale(row,1-pow(q,j-1,MOD))))
    bnd = ops.divdiff(sub(s0,main))
    assert sum_z(sub(s0,main))=={}
    assert mul(sub(Z,ONE),bnd)==sub(s0,main)

    for side,w,G in [(0,W,L0),(1,W1,L1)]:
        gamma = sub(ONE,mul(sub(ONE,mul(U,Z)),sub(ONE,mul(V,Z)),
                            power(mul(w,Z)),power(mul(Y,Z))))
        g = {h:{(a,b,c,0,t):u for (a,b,c,j,t),u in gamma.items() if j==h}
             for h in range(1,m+1)}
        T, RY = {},{}
        for h in g:
            S = power(sub(shift(logp,h),logp),True)
            RY[h] = mul(S,power(sub(ONE,HY)))
            T[h] = mul(S,power(sub(ONE,H(h,True))))
        def push(f,layers):
            return add(*(mul(g[h],layers[h],shift(f,h)) for h in g))
        if not side:
            F = sub(D,push(N,RY))
        else:
            F = mul(RY[1],shift(C,1))
            F = sub(F,mul(E,s0))
            F = sub(add(F,mul(E,main)),push(mul(HY,E,bnd),RY))
        F = crop(F)
        ref = mul(EY,apply(shift(raw,side),G))
        assert crop(ref)==crop(mul(EY,apply(mul(P,HY,F),G)))
        for i,layers in [(1,RY),(0,T)]:
            total = {}
            while F:
                total = add(total,F)
                F = neg(push(mul(ops.divdiff(H(i,True)),F),layers))
            F = total
        assert crop(apply(mul(A,F),G)) == crop(mul(EX,ref))
        assert not project(crop(F))
        assert {k:v for k,v in F.items() if not sum(k[:3])}==(
            mul(E,main) if side else sub(E,ONE))
        print("q",value,"transverse",n,"parameter order through",m-1,
              "side",side,"residual monomials",len(crop(F)))

if __name__=="__main__":
    for vals in [(2,4,4),(17,6,5),(10007,8,5)]:
        check(*vals)
