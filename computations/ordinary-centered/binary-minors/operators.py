"""Tests of the binary symbol change, the derivative maps and their prolongation."""
from functools import cache
from itertools import product
from math import comb, perm
from random import Random

PRIME=1000003
assert all(PRIME%j for j in range(2,1001))

def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0

def symbol(p,n):
    tested=0
    for q in range(p+1):
        for j,k,h in product(range(p+1),range(q+1),range(n+1)):
            # Coefficient of the h-th power of the second dual variable.
            left=comb(n,h)*perm(n-h+q-k,p-j)*perm(h+k,j)
            right=0
            for dx,dy in product(range(min(p-j,q-k)+1),range(min(j,k)+1)):
                i=dx+dy
                right+=(perm(n,p-i)*comb(p-j,dx)*comb(j,dy)*
                        perm(q-k,dx)*perm(k,dy)*choose(n-p+i,h-j+dy))
            assert left==right,(p,q,n,j,k,h)
            tested+=1
    return tested

@cache
def vectors(d,n):
    if d==1:
        return ((n,),)
    return tuple((i,)+v for i in range(n+1) for v in vectors(d-1,n-i))

def diff(v,k,j):
    return (v[0]-k+j,v[1]-j)+v[2:]

def factor(v,k,j):
    return perm(v[0],k-j)*perm(v[1],j)

def rank(cols):
    # Full rank modulo this prime is also full rank over the rationals.
    piv={}
    for v in cols:
        x={i:k%PRIME for i,k in v.items() if k%PRIME}
        while x:
            i=min(x)
            if i not in piv:
                inv=pow(x[i],-1,PRIME)
                piv[i]={u:z*inv%PRIME for u,z in x.items()}
                break
            coef=x[i]
            for j,y in piv[i].items():
                t=(x.get(j,0)-coef*y)%PRIME
                if t:
                    x[j]=t
                else:
                    x.pop(j,None)
    return len(piv)

def sample(p,n,d,seed):
    # Sparse rows above transverse degree p are enough to test the
    # triangular inverse. The highest transverse layers below are retained too.
    rand=Random(seed)
    U={w:rand.randrange(1,PRIME) for w in vectors(d,n) if sum(w[2:])<=p+1}
    def cols(k):
        for z,j in product(vectors(d,p),range(k+1)):
            c={}
            for w,coef in U.items():
                m=tuple(a+b for a,b in zip(w,z))
                v=factor(m,k,j)
                if v:
                    c[diff(m,k,j)]=v*coef
            yield c
    def bin_cols():
        for j,t in product(range(p+1),repeat=2):
            c={}
            for h in range(n+1):
                m=(n-h,h)+(0,)*(d-2)
                f=factor(m,p,j)
                if f:
                    c[h-j+t]=f*U[m]
            yield c
    assert rank(bin_cols())==(p+1)**2
    assert rank(cols(p))==(p+1)*len(vectors(d,p))
    r=p-1
    A=n+p+1
    good=[w for w in vectors(d,A) if w[0]+w[1]>=p]
    def combined():
        # Unknowns are the coefficients of H and of (p+1) independent
        # C_(p-1) preimages. Equate each p-th derivative to its image.
        for w in good:
            yield {(j,diff(w,p,j)):factor(w,p,j)
                   for j in range(p+1) if factor(w,p,j)}
        for j in range(p+1):
            for col in cols(r):
                yield {(j,k):v for k,v in col.items()}
    size=len(good)+(p+1)*p*len(vectors(d,p))
    assert rank(combined())==size,(p,n,d,size)
    return size

def main():
    count=sum(symbol(p,n) for p in range(1,9) for n in (p,p+1,(p+1)**2+2*p))
    print("exact symbol coefficient identities",count)
    print("p n letters combined-rank")
    total=0
    for p,d in [(1,2),(1,3),(1,4),(2,2),(2,3),(2,4),(3,2),(3,3),(4,2),(5,2)]:
        for offset in (0,3):
            n=(p+1)**2+2*p+offset
            size=sample(p,n,d,n+7*d)
            total+=size
            print(p,n,d,size,flush=True)
    print("combined columns",total)
    print("All tests passed.")
if __name__=="__main__":
    main()
