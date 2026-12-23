"""Test the labelled-slot commutators, with the off-kernel terms retained."""
from collections import Counter
from functools import cache
from itertools import permutations
from math import factorial,prod
from random import Random
assert __debug__

def combine(*terms):
    q=Counter()
    for scale,v in terms:
        for k,t in v.items():
            q[k]+=scale*t
    return {k:t for k,t in q.items() if t}

def E(i,j,f):
    g=Counter()
    for k,m in f.items():
        for l,t in enumerate(k[j]):
            if t:
                z=list(k)
                z[i]=tuple(n+(s==l) for s,n in enumerate(k[i]))
                z[j]=tuple(n-(s==l) for s,n in enumerate(k[j]))
                g[tuple(z)]+=m*t
    return {z:c for z,c in g.items() if c}

def swap(i,j,f):
    def exchange(v):
        t=list(v)
        t[i],t[j]=v[j],v[i]
        return tuple(t)
    return {exchange(v):n for v,n in f.items()}

def A(i,j,f):
    return E(i,j,swap(i,j,f))

@cache
def met(v):
    return prod(factorial(t) for k in v for t in k)

def dot(f,g):
    return sum(m*met(k)*g.get(k,0) for k,m in f.items())

def D(f,i,J):
    for j in sorted(J):
        f=E(i,j,f)
    return f

def test(f):
    a=len(next(iter(f)))-2
    d=a-1
    u,w=0,1
    J=set(range(2,a+2))
    G=D(f,u,J)
    Q={i:swap(u,i,D(f,u,J-{i})) for i in J}
    B=combine((1,G),*((1,q) for q in Q.values()))
    Y={i:D(G,w,J-{i}) for i in J}
    R={i:D(Q[i],w,J-{i}) for i in J}
    K=D(G,w,J)
    assert swap(u,w,K)==K
    lhs=rhs=err=normB=normG=0
    for i in J:
        assert E(w,i,Y[i])==K and A(u,i,R[i])==Y[i]
        assert swap(w,i,R[i])==R[i] and A(u,i,Q[i])==G
        S={j:D(Q[j],w,J-{i,j}) for j in J-{i}}
        for j,v in S.items():
            assert E(w,i,v)==R[j]
            assert E(w,j,v)==combine((1,E(w,i,E(i,j,v))),(-1,E(i,j,R[j])))
        N=combine(*((1,E(i,j,v)) for j,v in S.items()))
        L=D(B,w,J-{i})
        assert L==combine((1,Y[i]),(1,R[i]),(1,E(w,i,N)),
                          *((-1,E(i,j,R[j])) for j in J-{i}))
        t=E(i,w,Y[i])
        assert dot(t,t)==dot(K,K)
        adj=combine(*((1,E(i,j,Y[j])) for j in J-{i}))
        assert adj==combine((1,E(w,i,t)),(-d,Y[i]))
        normB+=dot(L,L)
        normG+=dot(Y[i],Y[i])
        lhs+=dot(Y[i],L)
        rhs+=dot(Y[i],Y[i])+a*dot(Y[i],R[i])
        err+=dot(t,combine((1,N),(-1,E(i,w,R[i]))))
        if not K:
            assert not t and dot(Y[i],R[i])>=0
            if d%2:
                assert not dot(Y[i],R[i])
    assert lhs==rhs+err
    if not K:
        assert not err and B and G and normB>=normG>0
    return int(not K),int(bool(err))

def samples(a,h,count,rand):
    z=(0,)*h
    for _ in range(count):
        def mon():
            numbers=rand.choices(range(h),k=a)
            return tuple(numbers.count(i) for i in range(h))
        yield {(z,z)+tuple(mon() for _ in range(a)):1}

def special(a):
    # Binary exterior alternating tensor lies in the mixed kernel.
    z=(0,0)
    return {(z,z)+tuple((i,a-i) for i in p):
       (-1)**sum(j>i for r,j in enumerate(p) for i in p[r+1:])
       for p in permutations(range(a))}

if __name__=='__main__':
    rand=Random(312)
    for a,h,count in [(2,2,21),(3,3,39),(4,3,24),(5,2,10)]:
        cases=[test(f) for f in samples(a,h,count,rand)]
        assert test(special(a))==(1,0)
        print('a',a,'letters',h,'labelled tests',count,'nonzero remainders',
              sum(j for i,j in cases),'binary alternating kernel verified',flush=True)
