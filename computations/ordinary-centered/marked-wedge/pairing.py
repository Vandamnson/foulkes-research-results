"""Audit unprojected jets and ranks after orthogonal projection for even gaps."""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations,product
from math import comb,prod
import sys
sys.path.insert(0,'../marked-line')
from line import matrices
sys.path.insert(0,'../even-gap-transfer')
from transfer import insert,PRIME as P

from descent import kernel,plus,weights

def bases(a,b,p):
 for k,xs,cols,ids in matrices(a,b,(1,)*p,True):
    h=weights(a,b,p)
    ker=[{xs[i]:v for i,v in y.items()} for y in kernel(cols)]
    assert len(ker)==h[k]-h[k-1],(a,b,p,k)
    if ker:yield k,ker

def put(I,u,v):
 if u in I or v in I or u==v:return None,0
 s=(-1)**(int(u>v)+sum((i>u)+(i>v) for i in I))
 return tuple(sorted(I+(u,v))),s

@cache
def ops(a,b,p):
 # Only i<j is needed in the two-form, with unnormalized exterior bases.
 N=a+b-1
 out=Counter()
 for r in range(N+1):
  for X in product(range(2),repeat=p):
   for Y in product(range(2),repeat=p):
    i,j=r+p-sum(X),N-r+p-sum(Y)
    if i>=j:continue
    out[(i,j)+tuple(s+t for s,t in zip(X,Y))]+=(-1)**(r+sum(X)+sum(Y))*comb(N,r)
 return [(*k[:2],k[2:],v) for k,v in out.items() if v]

def raise2(A,op):
 B=Counter()
 for (I,*T),c in A.items():
    for i,j,Z,v in op:
        J,sg=put(I,i,j)
        if sg:B[(J,)+tuple((s+t,) for (s,),t in zip(T,Z))]+=sg*c*v
 return {k:v%P for k,v in B.items() if v%P}

def norms(a,b,p):
 N=a+b+p-1
 V=[pow(comb(N,i),-1,P) for i in range(N+1)]
 M=[pow(comb(b-3,i),-1,P) for i in range(b-2)]
 def nn(x):return prod(V[i] for i in x[0])*prod(M[t] for (t,) in x[1:])%P
 return nn

def test(a,b,p):
    files=dict(bases(a,b,p))
    nn=norms(a,b,p)
    op=ops(a,b,p)
    for k,tar in bases(b,a,p):
        if k not in files:continue
        src=files.pop(k)
        Q=defaultdict(dict)
        for j,Y in enumerate(tar):
            for x,v in Y.items():Q[x][j]=v*nn(x)%P
        jet,paired={},{}
        for X in src:
            for _ in range((b-a)//2):X=raise2(X,op)
            forbidden={x:z for x,z in X.items()
                       if x[0][0]+x[0][1]<=x[1:].count((0,))}
            insert(jet,forbidden)
            vec={}
            for x,c in X.items():
                if x in Q:plus(vec,c,Q[x])
            insert(paired,vec)
        assert len(jet)==len(paired)==len(src)
        print(a,b,p,k,len(src),len(tar),len(jet),len(paired))
    assert not files

if __name__=='__main__':
    print("modulus",P)
    print("a b marks second source target forbidden-rank pairing-rank")
    for a,b,p in [(3,5,1),(3,5,2),(3,5,3),(4,6,1),(4,6,2),(3,7,1)]:
        test(a,b,p)
