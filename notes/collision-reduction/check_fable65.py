"""Independent exact checks by monomial enumeration, then Weyl alternation."""
from collections import Counter
from functools import lru_cache
from itertools import permutations,combinations,product
from math import comb
def compositions(n,r):
    if r == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for x in compositions(n-i,r-1):
                yield (i,)+x
def plus(x,y):
    return tuple(a+b for a,b in zip(x,y))
@lru_cache(None)
def sym(m,j,r):
    tab=[Counter() for _ in range(m+1)]
    tab[0][(0,)*r]=1
    for cell in compositions(j,r):
        for k in range(1,m+1):
            for x,c in tab[k-1].items():
                tab[k][plus(x,cell)]+=c
    return tab[-1]
def H(pi,r):
    f={(0,)*r:1}
    for j,m in Counter(pi).items():
        new=Counter()
        for x,a in f.items():
            for y,b in sym(m,j,r).items():
                new[plus(x,y)]+=a*b
        f=new
    return f
def diff(A,B):
    t=A.copy()
    t.subtract(B)
    return t
def schur(f):
    r=len(next(iter(f)))
    perms=[(tuple(p[i]-i for i in range(r)),(-1)**sum(p[i]>p[j] for i,j in combinations(range(r),2))) for p in permutations(range(r))]
    out={}
    for x in f:
        if x==tuple(sorted(x,reverse=True)):
            v=sum(s*f[plus(x,w)] for w,s in perms)
            if v:out[tuple(i for i in x if i)]=v
    return out
def parts(n,maxpart):
    if not n: yield ()
    for m in range(1,min(n,maxpart)+1):
        for t in parts(n-m,m):yield (m,)+t
def G(a,b,k,r):
    f=Counter()
    for p in parts(k,b):
        if len(p)<=a:f.update(H((b,)*(a-len(p))+tuple(b-i for i in p),r))
    return f
def check(a,b,r):
    direct=schur(diff(sym(b,a,r),sym(a,b,r)))
    rows=0
    for u in range(a*b//r+1):
        coeffs=[schur(diff(G(b,a,u-i,r-1),G(a,b,u-i,r-1))) for i in range(min(u,r-1)+1)]
        for p in parts(a*b-u,a*b):
            if len(p)>r-1: continue
            nu=p+(0,)*(r-1-len(p))
            if nu[-1]<u: continue
            c=0
            for i,t in enumerate(coeffs):
                for I in combinations(range(r-1),i):
                    mu=tuple(v+(j in I) for j,v in enumerate(nu))
                    c+=(-1)**i*t.get(tuple(j for j in mu if j),0)
            assert c==direct.get(tuple(j for j in nu+(u,) if j),0),(a,b,nu,u,c)
            rows+=1
    return rows,direct
if __name__=='__main__':
    print('H433 - H3331')
    for r in range(2,5):
        f=H((4,3,3),r);g=H((3,3,3,1),r)
        print(r,sum(f.values()),sum(g.values()),schur(diff(f,g)))
    for a,b in [(2,3),(2,5),(3,4),(3,5),(4,5)]:
        for r in (3,4):
            rows,direct=check(a,b,r)
            print(a,b,r,rows,'partitions checked',direct if (a,b)==(3,4) else '')
    print('two profile decompositions in rank 2')
    for a,b in [(3,4),(4,5),(5,6),(6,7)]:
        A,B,C,D=[H(p,2) for p in ((b,)*(a-1)+(b-2,),(b,)*(a-2)+(b-1,)*2,(a,)*(b-1)+(a-2,),(a,)*(b-2)+(a-1,)*2)]
        print(a,b,*[sum(f.values()) for f in (A,B,C,D)])
        print('B-C',schur(diff(B,C)) if a==3 else sum(B.values())-sum(C.values()))
        assert all(c>=0 for c in schur(diff(B,C)).values())
        assert schur(diff(D+C,B+A))=={(x+a,y+a):m for mu,m in schur(sym(a-2,a+1,2)).items() for x,y in [mu+(0,)*(2-len(mu))]}

def qmul(p,q):
    r=Counter()
    for i,c in p.items():
        for j,d in q.items():r[i+j]+=c*d
    return r
def times(p,*lengths,shift=0):
    f=Counter({j+shift:v for (i,j),v in p.items()})
    for n in lengths:
        f=qmul(f,Counter(range(n)))
    return f
if __name__=='__main__':
    checks=0
    for a in range(2,10):
        for b in range(a+1,14):
            A,B,C,D=[H(p,2) for p in ((b,)*(a-1)+(b-2,),(b,)*(a-2)+(b-1,)*2,(a,)*(b-1)+(a-2,),(a,)*(b-2)+(a-1,)*2)]
            S=diff(C+D,A+B)
            assert times(diff(B,C),2,b-a,shift=a-2)==times(S,a-2,b)
            assert 2*(b-a)*sum(diff(B,C).values())==b*(a-2)*sum(S.values())
            checks+=1
    print('Verified the polynomial obstruction identity for',checks,'degree pairs')
