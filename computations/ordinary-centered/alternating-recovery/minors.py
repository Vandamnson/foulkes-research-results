"""Two direct determinant lifts in the polynomial ring on labeled columns."""
from collections import Counter
from functools import cache
from itertools import permutations, product, combinations, combinations_with_replacement
from operators import powers,weight,parity,add,sub,clean,rank,steps,mark,corrected,extract
assert __debug__


def plus(X,Y):
    return tuple(map(add,X,Y))


def det(a):
    return {seq:parity(seq) for seq in permutations(powers(a,1))}


def squared(a):
    c=Counter()
    for p,z in det(a).items():
        for r,w in det(a).items():
            c[plus(p,r)]+=z*w
    return clean(c)


@cache
def one(u,M,a,t):
    return _lift({(u,M):1},a,t)


def lift(G,a,t):
    ans=Counter()
    for (u,M),c in G.items():
        for N,v in one(u,M,a,t).items():
            ans[N]+=c*v
    return clean(ans)


def _lift(G,a,t):
    m=det(a) if t==1 else squared(a)
    # Terms of (11) or (13) with distinguished position zero.
    rooted=Counter()
    for (u,M),v in G.items():
        for N in set(permutations(M)):
            s=v*(parity(N) if t==1 else 1)
            for d,c in m.items():
                target=plus(N,d)
                if t==1 or target==tuple(sorted(target)):
                    rooted[u,target]+=s*c
    # For the unsquared determinant explicitly check the orbit equality.
    assert all(rooted[u,N]==rooted[u,tuple(sorted(N))] for u,N in list(rooted))
    # Store the actual coefficient at the sorted representative.
    out=Counter()
    for (u,N),v in rooted.items():
        for i in range(a+1):
            row=N[:i]+(u,)+N[i:]
            if row==tuple(sorted(row)):
                out[row]+=v
    return clean(out)


def first(a):
    target=(a,)*a
    M=[(sub(target,weight(T)),T) for T in combinations(powers(a,a-1),a)
       if min(sub(target,weight(T)))>=0]
    L={m:lift({m:1},a,1) for m in M}
    rel=[mark(sub(target,weight(T)),T) for T in combinations(powers(a,a-1),a+1)
         if min(sub(target,weight(T)))>=0]
    for col in rel:
        assert not lift(col,a,1)
    r=rank(L.values())
    assert rank(rel)==len(M)-r==len(rel)
    X=[T for T in combinations(powers(a,a),a) if weight(T)==target]
    assert rank(lift(corrected(T),a,1) for T in X)==len(X)
    print("one determinant",a,target,"ambient",len(M),"image",r,"relations",len(rel),"corrected",len(X))


def symmetric(M,q):
    c=Counter()
    for N in set(permutations(M)):
        for seq in product(*(steps(p,q) for p in N)):
            z,u,w=zip(*seq)
            if u==tuple(sorted(u)):
                from math import prod
                c[weight(z),u]+=prod(w)
    return clean(c)


def second(a):
    target=(a-1,)*a
    X=[T for T in combinations_with_replacement(powers(a,a-1),a) if weight(T)==target]
    D=[symmetric(t,1) for t in X]
    L=[lift(g,a,2) for g in D]
    assert rank(L)==rank(D)
    print("two determinants",a,target,"source",len(X),"extraction and lift",rank(L))


if __name__=="__main__":
    for a in [2,3]:
        first(a)
    for a in [2,3,4]:
        second(a)
