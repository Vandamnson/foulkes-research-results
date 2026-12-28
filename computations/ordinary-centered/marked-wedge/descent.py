"""Compare the exterior image, the shear kernel and pure multiplication, modulo P."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement as multisets, permutations, product
from functools import cache
from math import comb
import sys
sys.path.insert(0,'../even-gap-transfer')
from transfer import insert,PRIME as P
sys.path.insert(0,'../marked-line')
from full import chi,ordinary
from cluster import parts as partitions

@cache
def weights(n,c,p):
    a=Counter()
    if n*c<p:return a
    for nu in partitions(p):
        if len(nu)+2>n:continue
        f=chi(nu,(1,)*p)
        for j,v in enumerate(ordinary(n,c,nu)):
            if v:a[j]+=v*f
    return a

def plus(A,c,B):
    if not c: return
    for k,x in B.items():
        v=(A.get(k,0)+c*x)%P
        if v:A[k]=v
        else:A.pop(k,None)

def kernel(cols):
    rows={}
    for i,col in enumerate(cols):
        r={i:1}
        while col:
            j=min(col)
            a=col[j]
            if j not in rows:
                b=pow(a,-1,P)
                rows[j]=({k:v*b%P for k,v in col.items()},{k:v*b%P for k,v in r.items()})
                break
            v,w=rows[j]
            plus(col,-a,v)
            plus(r,-a,w)
        if not col:yield r

def parts(p):
    if p==0:
        yield ()
    else:
        for A in parts(p-1):
            yield A+((p,),)
            for i,T in enumerate(A):
                yield A[:i]+(T+(p,),)+A[i+1:]

def raw(n,c,p):
    # Occupied sites are ordered by their least label. I records the pure monomial.
    for A in parts(p):
        if len(A)>n:continue
        for R in product(*(range(c-len(T)+1) for T in A)):
            for I in multisets(range(c+1),n-len(A)):
                yield A,R,I

def shear(x):
    A,R,I=x
    for i,T in enumerate(A):
        for j,t in enumerate(T):
            for h in (0,1):
                if len(T)==1:
                    yield t,h,A[:i]+A[i+1:],R[:i]+R[i+1:],tuple(sorted(I+(R[i]+h,)))
                else:
                    L=list(zip(A,R))
                    L[i]=(T[:j]+T[j+1:],R[i]+h)
                    B,S=zip(*sorted(L))
                    yield t,h,B,S,I

@cache
def K(n,c,p):
    grades=defaultdict(list)
    ret=defaultdict(list)
    for x in raw(n,c,p):grades[sum(x[1])+sum(x[2])].append(x)
    for w,X in grades.items():
        for z in kernel({a:1 for a in shear(x)} for x in X):
            ret[w].append({X[i]:v for i,v in z.items()})
    assert {w:len(v) for w,v in ret.items()}==weights(n,c,p),(n,c,p)
    return dict(ret)

def anti(I):
    if len(set(I))<len(I):return None,0
    return tuple(sorted(I)),(-1)**sum(i>j for t,i in enumerate(I) for j in I[t+1:])

@cache
def vand(I):
    # Unnormalised symmetrization on the pure sites, times the Vandermonde.
    R=Counter()
    for M in permutations(I):
        J,t=anti(tuple(i+j for i,j in enumerate(M)))
        if t:R[J]+=t
    return {J:x for J,x in R.items() if x}

@cache
def ext(q,I):
    # Multiply in each pure slot by the product of brackets with occupied slots.
    H=Counter({((0,)*q,J):v for J,v in vand(I).items()})
    for i in range(q):
        G=Counter()
        for (R,J),v in H.items():
            for X in product(range(2),repeat=len(J)):
                L=tuple(j+x for j,x in zip(J,X))
                if len(set(L))<len(L):continue
                k=len(J)-sum(X)
                G[R[:i]+(R[i]+k,)+R[i+1:],L]+=v*(-1)**k
        H=G
    return [(R,J,v) for (R,J),v in H.items() if v]

def embed(Z):
    C=Counter()
    for (A,R,I),z in Z.items():
        for T,J,v in ext(len(A),I):
            C[A,tuple(r+t for r,t in zip(R,T)),J]+=z*v
    return {x:v%P for x,v in C.items() if v%P}

def wedge(C,J):
    D={}
    for (A,R,I),v in C.items():
        U,t=anti(I+J)
        if t:D[A,R,U]=t*v%P
    return D

def mul(Z,J):
    return {(A,R,tuple(sorted(I+J))):v for (A,R,I),v in Z.items()}

def test(s,c,d,p):
    n=s+d
    b=c-d
    assert b>=1
    src={w:list(map(embed,Z)) for w,Z in K(s,c,p).items()}
    tar=K(n,b,p)
    pure=K(s,b,p)
    W=defaultdict(list)
    for J in combinations(range(s+c),d):
        wt=sum(J)-comb(d,2)-s*d
        for w,cols in src.items():
            if w+wt in tar:W[w+wt].append((J,cols))
    tot=Counter()
    for w,X in sorted(tar.items()):
        if 2*w>n*b-p:continue
        basis={}
        for J in multisets(range(b+1),d):
            for Z in pure.get(w-sum(J),()):insert(basis,mul(Z,J))
        a=len(basis)
        basis={}
        for J,cols in W[w]:
            for C in cols:insert(basis,wedge(C,J))
        r=len(basis)
        for Z in X:insert(basis,embed(Z))
        k=len(X)+r-len(basis)
        assert a==k,(s,c,d,p,w,a,k,len(X))
        # Check containment of pure products in the actual target kernel as well.
        B={}
        for Z in X: assert insert(B,Z.copy())
        for J in multisets(range(b+1),d):
            for Z in pure.get(w-sum(J),()): assert not insert(B,mul(Z,J))
        f=1 if 2*w==n*b-p else 2
        tot.update({'target':f*len(X),'pure':f*a,'intersection':f*k})
    print(s,c,d,p,tot['pure'],tot['intersection'],tot['target'])

if __name__=='__main__':
    print("modulus",P)
    print("old degree inserted marks pure intersection target")
    for s,c,d,last in [(3,4,1,4),(3,5,2,4),(3,6,3,2),
                       (4,5,1,3),(4,6,2,2),(4,4,2,4)]:
        for p in range(1,last+1):
            test(s,c,d,p)
