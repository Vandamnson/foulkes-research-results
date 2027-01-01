"""Independent check of the two auxiliary tables by dual Jacobi--Trudi."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from math import factorial,prod

assert __debug__

def parts(n,small=1):
    if n==0:
        yield ()
    for i in range(small,n+1):
        for rest in parts(n-i,i):
            yield (i,)+rest

@cache
def info(n):
    ans=[]
    for shape in parts(n):
        c=Counter(shape)
        w=factorial(n)//prod(k**m*factorial(m) for k,m in c.items())
        # e(t) = prod(1-(-t)^k)/(1+t) on the standard representation.
        e=[1]
        for k in shape:
            z=e+[0]*k
            for j,v in enumerate(e):
                z[j+k]-=(-1)**k*v
            e=z
        for j in range(1,len(e)):
            e[j]-=e[j-1]
        assert e[-1]==0
        # h0,h1,h2 on the same representation.
        ans.append((w,e[:-1],(1,e[1],e[1]**2-e[2])))
    assert sum(w for w,_,_ in ans)==factorial(n)
    return ans

def determinant(M):
    # Integer Bareiss elimination, using a pivot in the same column.
    n=len(M)
    sign=prev=1
    for i in range(n-1):
        if M[i][i]==0:
            k=next((k for k in range(i+1,n) if M[k][i]),None)
            if k is None:
                return 0
            M[i],M[k]=M[k],M[i]
            sign=-sign
        p=M[i][i]
        for k in range(i+1,n):
            a=M[k][i]
            for j in range(i+1,n):
                M[k][j]=(p*M[k][j]-a*M[i][j])//prev
        prev=p
    return sign*M[-1][-1]

@cache
def I(n,rows):
    trans=tuple(sum(k>=j for k in rows) for j in range(1,rows[0]+1))
    entries=tuple(tuple(d-i+j for j in range(len(trans))) for i,d in enumerate(trans))
    scores=[0,0,0]
    for w,e,h in info(n):
        d=determinant([[e[k] if 0<=k<n else 0 for k in row] for row in entries])
        for j in range(3):
            scores[j]+=w*h[j]*d
    assert all(c>=0 and c%factorial(n)==0 for c in scores)
    return tuple(c//factorial(n) for c in scores)

def check(x,q):
    s=q+x
    a=s+1
    b=s+2
    B=b+x
    z=Counter()
    assert B+q<2*(a+1)
    for h in range(s-2):
        for m in combinations_with_replacement(range(1,q+1),h):
            nu=(q,)+m[::-1]
            rho=(B,)+nu
            assert a*b-sum(rho)-B>=a-1
            S=I(a,rho)[0]-sum(I(a-1,nu)[:x])
            T=I(b,rho)[0]-sum(I(b-1,nu)[:x+1])
            assert S>=I(a-1,nu)[x] and T>S
            z['count']+=1
            z['sum T-S']+=T-S
    print('x',x,'q',q,'labels',z['count'],'sum T-S',z['sum T-S'],flush=True)
    I.cache_clear()

for x in (1,2):
    for q in range(3,8 if x==1 else 5):
        check(x,q)
