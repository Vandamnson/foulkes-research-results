"""Check signs in the marked matching proof by expanding physical colors."""
from collections import Counter
from itertools import combinations

def partitions(n,lim=None):
    if n==0:
        yield ()
    for k in range(1,min(n,n if lim is None else lim)+1):
        for p in partitions(n-k,k):
            yield (k,)+p

def expand(d,edges,m):
    P={tuple(int(i==m) for i in range(len(d))):1}
    for i,j in edges:
        Q=Counter()
        for u,a in P.items():
            for x,sign in ((i,1),(j,-1)):
                v=list(u)
                v[x]+=1
                if sum(n>1 for n in v)<=1:
                    Q[tuple(v)]+=a*sign
        P={u:a for u,a in Q.items() if a}
    assert tuple([1]*len(d)) in P
    scalar=P[tuple([1]*len(d))]
    result=Counter()
    for u,a in P.items():
        for r in range(len(d)):
            if u[r]==d[r]+1 and all(n<=1 for i,n in enumerate(u) if i!=r):
                B=tuple(i for i,n in enumerate(u) if n==0)
                assert len(B)==d[r]
                num=-2*a*(-1)**(d[r]+1)
                assert not num%scalar
                result[r,B]+=num//scalar
    return result

def verify(active,m,perm):
    s=len(active)
    t=sum(active)
    b=t+1
    d=active+(0,)*(b-s)
    leaves=iter(i for i in range(s,b) if i!=m)
    edges=[]
    satellite={}
    expected=Counter()
    for i in range(s):
        satellite[i]=tuple(next(leaves) for _ in range(d[i]-1+(i==m)))
        edges.extend((i,l) for l in satellite[i])
    assert next(leaves,None) is None
    for i in range(s,b):
        expected[i,()]+=2
    if m<s:
        expected[m,satellite[m]]=2
    for i,j in zip(perm[::2],perm[1::2]):
        edges.extend([(i,j)]*2)
        for u,v in ((i,j),(j,i)):
            expected[u,(v,)+satellite[u]]+=1
            for l in satellite[v]:
                expected[u,tuple(sorted((l,)+satellite[u]))]-=1
    assert expand(d,edges,m)==expected

def main():
    for b in range(4,18,2):
        cases=0
        for p in partitions(b-1):
            s=len(p)
            e=b-1-s
            q=sum(x>=2 for x in p)
            assert 2*(e+1)*(s-(s%2==0))!=2*p.count(2)+(2*e+1-2*(s%2))*(s-q)
            for m in (range(s) if s%2 else (s,)):
                rest=tuple(i for i in range(s) if i!=m)
                for i,j in combinations(rest,2):
                    perm=(i,j)+tuple(x for x in rest if x not in (i,j))
                    verify(p,m,perm)
                    cases+=1
                if not rest:
                    verify(p,m,())
                    cases+=1
        print(b,cases,flush=True)

if __name__=='__main__':
    main()
