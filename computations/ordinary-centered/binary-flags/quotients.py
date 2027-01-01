"""Compute highest quotient spaces and canonical ranks using sparse matrices mod a prime."""
from primitive import P as mult, F as flag
from functools import cache
from collections import Counter
from itertools import combinations
from math import comb
prime=1000003

@cache
def basis(n,c,B,p,minpair=(0,0)):
    if B<0 or p<0 or B+p>n*c or p<n*minpair[0]:return ()
    if not n:return ((),) if B==p==0 else ()
    V=[]
    for r in range(minpair[0],min(c,p//n)+1):
        y0=minpair[1] if r==minpair[0] else 0
        for y in range(y0,min(B,c-r)+1):
            u=(r,y)
            V.extend((u,)+t for t in basis(n-1,c,B-y,p-r,u))
    return tuple(V)
def addinto(v,w,scalar):
    for k,t in w.items():
        z=(v.get(k,0)+scalar*t)%prime
        if z:v[k]=z
        elif k in v:del v[k]
def reduce_mod(v,R):
    # Loops over supported pivot columns, allowing new lower terms.
    out={}
    while v:
        i=max(v)
        if i in R:addinto(v,R[i],-v[i])
        else:out[i]=v.pop(i)
    return out
def insert(v,R):
    while v:
        i=max(v)
        if i in R:addinto(v,R[i],-v[i])
        else:
            c=pow(v[i],-1,prime)
            R[i]={j:k*c%prime for j,k in v.items()}
            return True
    return False
def kernel(cols):
    R={};W=[];cnt=0
    for i,v in enumerate(cols):
        w={i:1}
        while v:
            j=max(v)
            if j in R:
                u,q=R[j]
                t=v[j]
                addinto(v,u,-t);addinto(w,q,-t)
            else:
                c=pow(v[j],-1,prime)
                R[j]=({k:x*c%prime for k,x in v.items()},{k:x*c%prime for k,x in w.items()})
                cnt+=1
                break
        if not v:W.append(w)
    return W

@cache
def choices(a,r,y):
    L=tuple(range(a))
    out=[]
    for w in combinations(L,r):
        for v in combinations([i for i in L if i not in w],y):
            out.append(tuple((int(i in w),int(i in v)) for i in L))
    return out
def apply_slot(U,r,y):
    d=Counter()
    for m in choices(len(U),r,y):
        v=tuple(sorted((x+z,b+c) for (x,b),(z,c) in zip(U,m)))
        d[v]+=1
    return d
@cache
def component(a,b,j,B,p,T):
    if T:
        return {w:i for i,w in enumerate(basis(b,a,B,p,(0,j)))},{}
    V={w:i for i,w in enumerate(basis(a,b,B,p))}
    R={}
    for s in range(j):
        for w in basis(a,b-1,B-s,p):
            q={V[u]:m for u,m in apply_slot(w,0,s).items()}
            insert(q,R)
    return V,R
def highest(a,b,j,B,p,T):
    D,R=component(a,b,j,B,p,T)
    E,S=component(a,b,j,B-1,p,T)
    G,H=component(a,b,j,B+1,p-1,T)
    good=[v for v,i in D.items() if i not in R]
    def cols():
        for v in good:
            c,d=Counter(),Counter()
            for i,(r,y) in enumerate(v):
                for U,Z,w,u in [(E,c,(r,y-1),y),(G,d,(r-1,y+1),r)]:
                    if not u:continue
                    t=tuple(sorted(v[:i]+(w,)+v[i+1:]))
                    if t in U:Z[U[t]]+=u
            vec=reduce_mod(c,S)
            vec.update({len(E)+i:k for i,k in reduce_mod(d,H).items()})
            yield vec
    return good,kernel(cols())
@cache
def phi(a,word):
    if not word:return {((0,0),)*a:1}
    r,y=word[-1]
    C=phi(a,word[:-1]);V=Counter()
    mul=pow(comb(a,r)*comb(a-r,y),-1,prime)
    for w,s in C.items():
        for v,k in apply_slot(w,r,y).items():
            V[v]=(V[v]+s*k*mul)%prime
    return dict(V)
def test(a,b,j,B,p,r=0):
    lam=(a*b-B-p,B,p)
    src,sh=highest(a,b,j,B,p,False)
    tgt,th=highest(a,b,j,B,p,True)
    D,R=component(a,b,j,B,p,False)
    expected=[flag(a,b,lam,t,j) for t in (False,True)]
    if r:
        # The unique shifted label has a two-row straightening.
        M=(lam[0]-a*j+j*(j-1)//2,B-j*(j-1)//2,p)
        gamma=(M[1]-1,M[0]+1,p)
        expected=[expected[t]+(-1)**(j+1)*mult(a,b-j,gamma,t) for t in (False,True)]
    assert [len(sh),len(th)]==expected,(a,b,j,lam,len(sh),len(th),expected)
    image={}
    for h in th:
        v={}
        for k,m in h.items():
            addinto(v,{D[w]:s for w,s in phi(a,tgt[k]).items()},m)
        insert(reduce_mod(v,R),image)
    size=len(image)
    for h in sh: insert({D[src[k]]:m for k,m in h.items()},image)
    assert size==len(image)==len(sh),(a,b,j,lam,len(image),len(sh))
    print('a,b,j',a,b,j,'lambda',lam,'S,T',expected,'rank',len(image),'wall',bool(r),flush=True)
    for z in (component,basis,phi):z.cache_clear()
if __name__=='__main__':
    for a,b,j,B,p in [(3,4,1,4,2),(4,4,1,4,2),(5,5,1,5,3),(5,6,2,10,2),(5,6,2,8,3),(6,5,2,8,2),(7,5,3,9,3),(5,6,1,8,2),(5,7,2,12,3),(6,7,2,15,2),(6,8,2,18,2),(5,11,2,23,2)]:
        test(a,b,j,B,p)
    for a,b,j,B,p in [(5,6,2,11,2),(5,7,3,13,2),(5,10,2,21,2),(5,11,3,23,2)]:
        test(a,b,j,B,p,1)

def binary_step(a,b,B,p,T):
    V,K=highest(a,b-1,2,B-2,p,T)
    W,L=highest(a,b,2,B,p,T)
    D,R=component(a,b,2,B,p,T)
    image={}
    for h in K:
        v={}
        for k,m in h.items():
            w=V[k]
            if T:
                u=tuple(sorted(w+((0,2),)))
                addinto(v,{D[u]:1},m)
            else:
                addinto(v,{D[u]:s for u,s in apply_slot(w,0,2).items()},m)
        insert(reduce_mod(v,R),image)
    assert len(image)==len(K)
    size=len(image)
    for h in L:insert({D[W[k]]:m for k,m in h.items()},image)
    assert len(image)==len(L)
    print('Q2 ranks',a,b,B,p,'target' if T else 'source',len(K),size,len(L),flush=True)
    for z in (component,basis,phi):z.cache_clear()
if __name__=='__main__':
    for T in (False,True):
        binary_step(5,11,23,2,T)
        binary_step(7,5,9,3,T)
