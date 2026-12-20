"""Compare changed receiver sets with the smaller transfer spaces over Q."""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations,combinations_with_replacement
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"alternating-recovery"))
from operators import powers,weight,add,sub,rank
assert __debug__


def basis(n,c,h):
    return list(combinations_with_replacement(powers(h,c),n))


@cache
def marked(M,U):
    # The coordinates are sums over orbits. Do not sort a partial donor
    # list while there are still unprocessed edges.
    k=len(U)
    v={U+M:1}
    for i in range(k):
        for j in range(k,len(M)+k):
            new=Counter()
            for row,z in v.items():
                for e in powers(len(row[j]),1):
                    m=row[j][e.index(1)]
                    if m:
                        r=list(row)
                        r[i]=add(r[i],e)
                        r[j]=sub(r[j],e)
                        new[tuple(r)]+=m*z
            v=new
    out=Counter()
    for T,z in v.items():
        out[tuple(sorted(T[:k])),tuple(sorted(T[k:]))]+=z
    return out


@cache
def split(N,k):
    out=Counter()
    for I in combinations(range(len(N)),k):
        U=tuple(N[j] for j in I)
        M=tuple(N[j] for j in range(len(N)) if j not in I)
        out[U,M]+=1
    return out


def change(D,j):
    z=Counter()
    for (U,M),x in D.items():
        for (T,L),t in split(U,j).items():
            for (R,N),r in split(M,j).items():
                z[tuple(sorted(L+R)),tuple(sorted(N+T))]+=x*t*r
    return z


def operators(a,g,h,wt):
    X=[M for M in basis(a,a+g,h) if weight(M)==wt]
    Y=[N for N in basis(a+g,a,h) if weight(N)==wt]
    assert X and Y
    cols=[]; Mcols=[]
    changed=defaultdict(list)
    for v in X:
        D=marked(v,((0,)*h,)*g)
        cols.append(D)
        lifted=Counter()
        out=Counter()
        for j in range(0,min(a,g)+1):
            J=change(D,j)
            assert sum(J.values())==comb(a,j)*comb(g,j)*sum(D.values())
            lifted.update(J)
            if not j:
                for (U,M),x in D.items():
                    out[tuple(sorted(U+M))]+=x
            else:
                rows=defaultdict(Counter)
                for (U,M),x in J.items():
                    rows[U][M]+=x
                for U,r in rows.items():
                    changed[j,weight(next(iter(r)))].append(r)
        direct=Counter()
        for N,x in out.items():
            for pair,z in split(N,g).items():
                direct[pair]+=x*z
        assert direct==lifted
        Mcols.append(out)
    assert rank(cols)==len(X)
    print("a g h",a,g,h,"weight",wt,"source target average",len(X),len(Y),rank(Mcols))
    for j in range(1,min(a,g)+1):
        R=defaultdict(list)
        for Q in basis(j,j,h):
            # Power polarization: S^j(S^j) on the first factor is evaluated
            # through the j by j square canonical map below.
            shared=diagonal(Q)
            for P in basis(a-j,a+j,h):
                wt0=weight(Q+P)
                if (j,wt0) not in changed:
                    continue
                r=Counter()
                for L,c in shared.items():
                    for (U,M),x in marked(P,L).items():
                        r[tuple(sorted(U+M))]+=c*x
                R[wt0].append(r)
        size=test=ambient=0
        for k,w in changed:
            if k!=j:
                continue
            r=rank(R[w])
            assert r==rank(R[w]+changed[j,w])
            size+=r
            observed=rank(changed[j,w])
            assert observed==r
            test+=observed
            ambient+=sum(weight(V)==w for V in basis(a,a,h))
        print("  exchanged",j,"coefficient span, R, ambient",test,size,ambient,flush=True)


@cache
def diagonal(Q):
    # Distribute each degree-j slot bijectively across j columns.
    from itertools import permutations,product
    j=len(Q)
    h=len(Q[0])
    seqs=[]
    for row in Q:
        letters=tuple(i for i,n in enumerate(row) for _ in range(n))
        seqs.append(set(permutations(letters)))
    d=Counter()
    for table in product(*seqs):
        T=tuple(sorted(tuple(x.count(i) for i in range(h)) for x in zip(*table)))
        d[T]+=1
    return d


if __name__=="__main__":
    for a,g,h in [(2,2,2),(3,1,3),(3,2,3),(3,3,2),(4,1,2),(4,2,2)]:
        operators(a,g,h,tuple((a*(a+g)+h-i-1)//h for i in range(h)))
