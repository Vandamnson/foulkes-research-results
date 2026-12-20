"""Recovery in several slots, and a linear system for unknown pair weights."""
from itertools import permutations
from harmonic import *


def replace(L,i,v):
    return L[:i]+(v,)+L[i+1:]


def route(U,V,i,j):
    out={}
    for e in powers(len(V[j]),1):
        if (c:=V[j][e.index(1)]):
            out[replace(U,i,add(U[i],e)),replace(V,j,sub(V[j],e))]=c
    return out


def D(U,V):
    ans={(U,V):1}
    for i in range(len(U)):
        for j in range(len(V)):
            ans=apply(ans,lambda u,v:route(u,v,i,j))
    return ans


def earmark(Z,i):
    def image(M,U,V):
        t=add(M[i],U[i])
        return {(replace(M,i,e),replace(U,i,sub(t,e)),V):F(t[e.index(1)],sum(t))
                for e in powers(len(t),1) if t[e.index(1)]}
    return apply(Z,image)


def change(Z,i,pair=energy):
    def image(M,U,V):
        ans=Counter()
        for j,v in enumerate(V):
            for (u,w),c in pair(U[i],v).items():
                ans[M,replace(U,i,u),replace(V,j,w)]+=c
        return ans
    A=apply(Z,image)
    return plus((1,A),(-1,earmark(A,i)))


def recover(Z,i,a):
    p=earmark(Z,i)
    return plus((1,p),(2*(a+1),change(p,i)))


def sample(a,k,h,T,M):
    empty=((0,)*h,)*k
    Z={(M,u,v):c for (u,v),c in D(empty,T).items()}
    B=Z
    for i in range(k):
        B=earmark(B,i)
    # Independent computation with one letter already at each receiver.
    C=D(M,T)
    assert plus((1,C))==plus((1,{(tuple(add(x,y) for x,y in zip(M,u)),v):c
                                 for (marks,u,v),c in Z.items()}))
    for order in permutations(range(k)):
        Y=B
        for i in order:
            Y=recover(Y,i,a)
        assert Y==Z
    return len(Z),len(B)


def examples(a,k,h):
    if h==2 and (a,k)==(2,2):
        cases=product(product(powers(h,a+k),repeat=a),product(powers(h,1),repeat=k))
    else:
        S=powers(h,a+k)
        M=powers(h,1)
        cases=[(tuple(S[(i*(len(S)-1)//(a-1)+j)%len(S)] for i in range(a)),
                tuple(M[(i+j)%h] for i in range(k))) for j in range(3)]
    sizes=[sample(a,k,h,T,M) for T,M in cases]
    print("a k h",a,k,h,"inputs",len(sizes),"orders",len(tuple(permutations(range(k)))),
          "longest marked expansion",max(t for s,t in sizes))


def unknown(a):
    # Symmetric sums with a single exceptional donor. Normalize the top
    # (r=0) eigenspace to zero and solve for the other a values.
    x=(1,0)
    y=(0,1)
    c=a+1
    rows=[]
    for r in range(1,a+1):
        S=((c,0),)*(a-1)+((c-r,r),)
        if r==1:
            S=((c,0),)*a
        marks=(y if r==1 else x,)
        Z=Counter()
        for j in range(a):
            Z.update({(marks,u,v):w for (u,v),w in
                      D(((0,0),),S[j:]+S[:j]).items()})
        PZ=earmark(Z,0)
        cols=[change(PZ,0,lambda u,v:projectors(u,v)[l]) for l in range(1,a+1)]
        rhs=plus((F(1,2*c),Z),(F(-1,2*c),PZ))
        for key in set(rhs).union(*(set(z) for z in cols)):
            rows.append([z.get(key,F(0)) for z in cols]+[rhs.get(key,F(0))])
    for j in range(a):
        k=next(i for i in range(j,len(rows)) if rows[i][j])
        rows[k],rows[j]=rows[j],rows[k]
        rows[j]=[F(x,rows[j][j]) for x in rows[j]]
        for i in range(len(rows)):
            if i!=j and rows[i][j]:
                rows[i]=[x-rows[i][j]*y for x,y in zip(rows[i],rows[j])]
    assert not any(any(row) for row in rows[a:])
    solution=[row[-1] for row in rows[:a]]
    assert solution==[harmonic(a-r)-harmonic(a) for r in range(1,a+1)]
    print("a",a,"unique normalized values"," ".join(map(str,solution)))


if __name__=="__main__":
    for params in [(2,2,2),(3,1,3),(3,2,3),(3,3,2),(4,1,3)]:
        examples(*params)
    for a in range(2,8):
        unknown(a)
