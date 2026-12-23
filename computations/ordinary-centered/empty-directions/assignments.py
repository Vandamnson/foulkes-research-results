"""Compare two separate decomposition conditions with simultaneous assignments."""
from itertools import product,permutations
from math import comb
from directions import rank,Counter,clean
assert __debug__


def basis(limits,weight):
    if not limits:
        if not weight:
            yield ()
        return
    for t in range(max(0,weight-sum(limits[1:])),min(weight,limits[0])+1):
        for rest in basis(limits[1:],weight-t):
            yield (t,)+rest


def matrix(a,r,t,pairs):
    # Position 0 and 1 are the two exterior variables treated as labelled.
    d=[a-i for i in r]
    columns=[]
    for assignment in pairs:
        degrees=[a,a]+d
        for u,i in assignment:
            degrees[u]=r[i]
            degrees[2+i]=0
        for M in basis(degrees,t-sum(d[i] for u,i in assignment)):
            col={M:1}
            for u,i in assignment:
                vals=Counter()
                for J,c in col.items():
                    for b in range(d[i]+1):
                        W=list(J)
                        W[u]+=b
                        W[2+i]+=d[i]-b
                        vals[tuple(W)]+=c*(-1)**b*comb(d[i],b)
                col=clean(vals)
            columns.append(col)
    return columns


def compact_rank(cols,p):
    uses=Counter(k for v in cols for k in v)
    ids={k:i for i,k in enumerate(sorted(uses,key=uses.get))}
    return rank([{ids[k]:v for k,v in u.items()} for u in cols],p)


def separate(a,r):
    n=len(r)
    t=((n+2)*a-sum(r))//2
    C=[matrix(a,r,t,[[(u,i)] for i in range(n)]) for u in range(2)]
    H=matrix(a,r,t,[[(0,i),(1,j)] for i,j in permutations(range(n),2)])
    p=None if a<=7 else 10009
    left=compact_rank(C[0],p)
    both=compact_rank(C[0]+C[1],p)
    inner=compact_rank(H,p)
    # Symmetry exchanges the two single-position maps. The pair map
    # is in both by expansion of the other bracket in monomials.
    assert left==len(C[0])==len(C[1])
    assert inner==len(H)==2*left-both
    print('a',a,'sizes',r,'weight',t,'single',left,'union rank',both,
          'intersection and assignment dimension',inner,
          'over Q' if not p else 'certified via 10009',flush=True)


def truncation(a,r,j):
    # Evaluate the free active position at s=(1,0). Each assigned bracket
    # acquires -x_2 and drops by one power. Work directly modulo x_2^d_j.
    d=[a-i for i in r]
    cols=[]
    for sigma in permutations(i for i in range(len(d)) if i!=j):
        for L in product(*(range(1+r[i]) for i in sigma)):
            cols0={((0,)*len(L),(0,)*len(d)):1}
            for u,i in enumerate(sigma):
                v=Counter()
                for (b,c),z in cols0.items():
                    for l in range(min(d[i],d[j]-L[u]-1)):
                        B=list(b)
                        V=list(c)
                        B[u]=L[u]+l+1
                        V[i]=d[i]-1-l
                        v[tuple(B),tuple(V)]+=z*(-1)**(l+1)*d[i]*comb(d[i]-1,l)
                cols0=clean(v)
            cols.append(cols0)
    rk=compact_rank(cols,10009)
    assert rk==len(cols)
    print('a',a,'sizes',r,'free index',j,'truncated columns',len(cols),
          'rank modulo 10009',rk,flush=True)


if __name__=='__main__':
    for a,r in [(5,(1,1)),(7,(1,1,1)),(9,(2,1,1)),(11,(2,2,1)),(9,(1,1,1,1))]:
        separate(a,r)
    for a,r in [(7,(1,1,1)),(9,(2,1,1)),(9,(1,1,1,1)),(11,(2,1,1,1))]:
        for i in sorted(set(r)):
            truncation(a,r,r.index(i))
