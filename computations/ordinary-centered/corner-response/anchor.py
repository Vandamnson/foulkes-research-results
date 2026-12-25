"""Full-set normalization, anchor and directional insertion over two colors."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"cycle-roots"))
from recurrence import blocks,cycles,canon,embed,multiply,add
assert __debug__


def check(n,m,tally):
    V=tuple(range(n))
    U=tuple(range(n,n+m))
    N=n+m
    ident=tuple(range(N))

    @cache
    def products(A,B):
        # Second entry is the raw derivative adding every block with one 2-cycle
        # in color one and one singleton in color two, at unit coefficient.
        if not A and not B:
            return {ident:1},{}
        root=(A+B)[0]
        s,d=products(A[1:] if A else A,B if A else B[1:])
        s,d=Counter(s),Counter(d)
        for i in range(len(A)+1):
            for j in range(len(B)+1):
                if not i+j:
                    continue
                for a in combinations(A,i):
                    for b in combinations(B,j):
                        if root not in a+b:
                            continue
                        s1,d1=products(tuple(k for k in A if k not in a),tuple(k for k in B if k not in b))
                        for (r,t,w),terms in blocks(i,j).items():
                            for u,c in terms:
                                v=embed(N,u,a+b)
                                for k,y in s1.items():
                                    s[multiply(v,k)]+=c*y
                                    if (r,t)==((2,),(1,)):
                                        d[multiply(v,k)]+=2*y
                                for k,y in d1.items():
                                    d[multiply(v,k)]+=c*y
        return s,d

    @cache
    def raw(l,r,t,deriv=False):
        out=Counter()
        A=V[bool(l):]
        L=canon(((l,) if l else ())+r+t)
        for a in permutations(A,max(0,l-1)+sum(r)):
            for b in permutations(U,sum(t)):
                perm=embed(N,L,((0,) if l else ())+a+b)
                rest=products(tuple(k for k in A if k not in a),tuple(k for k in U if k not in b))[deriv]
                for k,w in rest.items():
                    out[multiply(perm,k)]+=w
        return out

    @cache
    def patterns(p):
        return sorted({tuple(sorted(cycles(a))) for a in permutations(range(p))})

    for i in range(n+1):
        for j in range(m+1):
            for r in patterns(i):
                for t in patterns(j):
                    target=raw(0,r,t)
                    # The distinguished letter can belong to the prescribed
                    # pattern, an unused singleton, or a site block.
                    got=Counter(raw(1,r,t))
                    for idx,l in enumerate(r):
                        add(got,raw(l,r[:idx]+r[idx+1:],t),l)
                        tally['distinguished hits']+=1
                    for u in range(1,n-i+1):
                        for v in range(m-j+1):
                            for g,h,w in blocks(u,v):
                                for idx,l in enumerate(g):
                                    add(got,raw(l,r+g[:idx]+g[idx+1:],t+h),l*w)
                                    tally['site attachments']+=1
                    assert got==target
                    tally["anchors"]+=1
                    tally["group algebra entries"]+=len(got.keys()|target.keys())
                    if r:
                        l=r[0]
                        spec=raw(l,r[1:],t)
                        # On taking trace, use cycle types on each color.
                        def typ(tab):
                            out=Counter()
                            for k,y in tab.items():
                                key=tuple(sorted(cycles(k[:n]))),tuple(sorted(cycles(tuple(x-n for x in k[n:]))))
                                out[key]+=y
                            return out
                        assert typ(target)==typ({k:n*y for k,y in spec.items()})
                        tally["centralization by type"]+=1
                    for l in range(n-i+1):
                        if i+l+2>n or j+1>m:
                            continue
                        deriv=raw(l,r,t,True)
                        added=raw(l,r+(2,),t+(1,))
                        assert deriv==added
                        assert any(deriv.values())
                        tally["directional insertions"]+=1
                        tally["distinguished directional insertions"]+=int(l>0)


if __name__=="__main__":
    tally=Counter()
    for n in range(1,7):
        for m in range(min(4,7-n)+1):
            check(n,m,tally)
    for k,v in sorted(tally.items()):
        print(k,v)
        assert v>0
