"""Integer checks of exterior identities and exhaustive private-label counts."""
from itertools import combinations
from random import Random
from collections import Counter
from vertices import det

stats=Counter()
rng=Random(81072)


def vector(n,i):
    return [n*int(k==i)-1 for k in range(n)]


def diff(n,a,b):
    return [int(k==a)-int(k==b) for k in range(n)]


def dot(x,y):
    return sum(i*j for i,j in zip(x,y))


def wedge_eval(ws,forms):
    return det([[dot(w,f) for w in ws] for f in forms])


def contracted(ws,S,idx):
    # Components of the contracted wedge in the outside coordinate basis
    return det([[w[i] for w in ws] for i in S+idx])


def check_contractions():
    # By relabeling, take S first, the omitted special label last,
    # and the designated outside set immediately after S.
    for n in range(3,13):
        for q in range(1,n-1):
            S=list(range(q))
            m=n-q
            for c in range(q,n-1):
                D=list(range(q,c+1))
                base=D[0]
                W=[diff(n,i,base) for i in D[1:]]
                a=[diff(n,i,base) for i in S]+W
                b=[vector(n,i) for i in S[:-1]+D]
                for ind in combinations(range(q,n),c-q):
                    idx=list(ind)
                    raw=contracted(W,[],idx)
                    assert contracted(a,S,idx)==raw
                    # n times v_i in each original column of the wedge
                    assert contracted(b,S,idx)==-(n**(c-1))*raw
                    stats['contraction coordinates']+=1
                    if q==1:
                        # The first vector is n v_0. Projection along it
                        # to the centered m sites gives n times u_j.
                        J=D[1:]
                        C=[vector(n,i) for i in [0]+J]
                        U=[vector(m,i-1) for i in J]
                        z=contracted(U,[],[i-1 for i in idx])
                        assert contracted(C,S,idx)*m**len(J)==m*n**len(J)*z
                        stats['single-site coordinates']+=1


def check_means():
    for m in range(4,14):
        for r in range(2,m):
            p=m-1
            C=list(range(r-1))
            for _ in range(6):
                forms=[[rng.randrange(-6,7) for j in range(m)] for i in C]
                def value(W):
                    return wedge_eval(W,forms)
                def g(t):
                    return value([diff(m,c,t) for c in C])
                assert sum(g(t) for t in range(m))*m**(r-1)==m*value([vector(m,c) for c in C])
                for j in range(r-1,m-1):
                    base=[diff(m,c,p) for c in C]
                    error=sum(value(base[:k]+[diff(m,p,j)]+base[k+1:]) for k in C)
                    assert g(j)==g(p)+error
                    stats['mean and replacement']+=1


def check_private():
    # Nonmaximal column labels outside D are all determined up to
    # relabeling. Record just the omissions within C (none or one).
    for n in range(7,16):
        for h in range(1,(n-1)//2+1):
            for r in (h,h+1):
                if r==1 or r+h>n-1:
                    continue
                s=n-r
                size=r-1
                # Use symmetry in the remaining columns. Equal sizes r
                # give no omissions. Mixed sizes miss zero or one.
                from itertools import combinations_with_replacement
                opts=[-1] if h==r else range(-1,size)
                for records in combinations_with_replacement(opts,s-1):
                    freq=Counter(records)
                    if any(freq[i]==s-1 for i in range(size)):
                        continue # second private member
                    errors=sum(freq[i]==s-2 for i in range(size))
                    if r>=3 or h==r or freq[-1]>=2:
                        assert errors<size
                        stats['single-private patterns']+=1
        for h in range(2,(n-1)//2+1):
            s=n-h-1
            assert s>=3
            assert (h-2)+s==n-3
            if n-1-h>=n-3:
                assert h==2 and s>n/2
            stats['orientation bounds']+=1

if __name__=="__main__":
    assert __debug__
    check_contractions()
    check_means()
    check_private()
    print(dict(stats))
