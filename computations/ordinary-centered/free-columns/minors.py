"""Check the differential minors, the wedge identity and reconstruction over Z."""
from itertools import permutations,combinations,product
from collections import Counter
from functools import lru_cache


def act(F,term,diff=False):
    result=Counter()
    for word,a in F.items():
        for indices,b in term:
            v=list(word)
            c=a*b
            for i in indices:
                if diff:c*=v[i]
                v[i]+= -1 if diff else 1
            if c:result[tuple(v)]+=c
    return {x:c for x,c in result.items() if c}


@lru_cache(None)
def minor(N,J):
    return [(tuple(i*N+j for i,j in enumerate(z)),
             (-1)**sum(a>b for t,a in enumerate(z) for b in z[t+1:]))
            for z in permutations(J)]


def check(N,k,heights,site):
    # Use k singleton factors and a product of initial minors.
    L=max(heights)*N
    single=[0]*L
    single[site]=k
    F={tuple(single):1}
    for q,d in enumerate(heights):
        J=tuple(sorted((q+i)%N for i in range(d))) if site else tuple(
            sorted((0,)+tuple(1+(q+i)%(N-1) for i in range(d-1))))
        assert len(set(J))==d and (site or 0 in J)
        F=act(F,minor(N,J))
    assert F
    sets=[list(combinations(range(N),d)) for d in heights]
    H={}
    G=Counter()
    for I in product(*sets):
        P=F
        for J in I:P=act(P,minor(N,J),True)
        if not P:continue
        if site==0:
            assert all(0 in J for J in I)
            assert list(P)==[tuple(single)]
        H[I]=P
        for J in I:P=act(P,minor(N,J))
        G.update(P)
    assert H
    x=next(iter(F))
    assert G[x]*F[x]>0
    assert all(G[m]*F[x]==G[x]*F.get(m,0) for m in F.keys()|G.keys())
    count=terms=0
    for j,d in enumerate(heights):
        parts=sets.copy()
        parts[j]=list(combinations(range(N),d+1))
        for I in product(*parts):
            out=Counter()
            for t,i in enumerate(I[j]):
                J=I[:j]+(I[j][:t]+I[j][t+1:],)+I[j+1:]
                R=act(H.get(J,{}),[((i,),(-1)**t)],True)
                terms+=len(R)
                out.update(R)
            assert not any(out.values())
            count+=1
    return len(H),count,terms,G[x]//F[x]


if __name__=='__main__':
    # Site 0 forces the maximal weight. For site N-1 vary the minors
    # to require actual cancellation in the differential equations.
    for N,k,h in [(5,11,(2,)),(5,12,(3,2)),(5,13,(3,3,2)),(6,24,(4,2))]:
        a=check(N,k,h,0)
        b=check(N,k,h,N-1)
        assert a[-1]==b[-1] and b[2]>0
        print('N k heights',N,k,h,'nonzero coordinates, wedge equations, terms, scalar',a,b)
