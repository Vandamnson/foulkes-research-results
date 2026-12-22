"""Integral transfer matrices in a multiset basis. Modular rank gives lower bounds."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
from math import prod

assert __debug__
prime=10009
assert all(prime%i for i in range(2,101))

@cache
def powers(h,d):
    if h==1:
        return ((d,),)
    return tuple((i,)+b for i in range(d+1) for b in powers(h-1,d-i))

def subtract(a,b):
    return tuple(x-y for x,y in zip(a,b))

def multisets(n,h,d,wt):
    powers_d=powers(h,d)
    def visit(k,i,w):
        if k==1:
            if i<len(powers_d) and w>=powers_d[i]:
                yield (w,)
            return
        for j in range(i,len(powers_d)):
            y=powers_d[j]
            if y[0]*k>w[0]:
                return
            v=subtract(w,y)
            if min(v)>=0:
                for rest in visit(k-1,j,v):
                    yield (y,)+rest
    yield from visit(n,0,wt)

@cache
def derivative(m):
    return tuple((e,subtract(m,e),m[e.index(1)])
                  for e in powers(len(m),1) if m[e.index(1)])

def transferred(M):
    # Symmetrize by averaging before and after transfer. Repeated words
    # do not need any additional normalization in this convention.
    ans=Counter()
    for word in product(*(derivative(m) for m in M)):
        u,N,c=zip(*word)
        ans[tuple(map(sum,zip(*u))),tuple(sorted(N))]+=prod(c)
    return dict(ans)

def rank(cols):
    # Start with output coordinates of small incidence.
    counts=Counter()
    for vec in cols:
        counts.update(vec.keys())
    order={k:i for i,k in enumerate(sorted(counts,key=counts.get))}
    piv={}
    for vec in cols:
        q={order[k]:x%prime for k,x in vec.items() if x%prime}
        while q:
            i=min(q)
            c=q[i]
            if i not in piv:
                b=pow(c,-1,prime)
                piv[i]={j:x*b%prime for j,x in q.items()}
                break
            for j,y in piv[i].items():
                x=(q.get(j,0)-c*y)%prime
                if x:
                    q[j]=x
                else:
                    q.pop(j,None)
    return len(piv)

def check(d,h):
    n=d+1
    wt=tuple((n*d+h-i-1)//h for i in range(h))
    X=list(multisets(n,h,d,wt))
    if n<=5 and h==3:
        assert X==[M for M in combinations_with_replacement(powers(h,d),n)
                   if tuple(map(sum,zip(*M)))==wt]
    cols=[transferred(M) for M in X]
    r=rank(cols)
    assert r==len(X)-(d==2 and h==3)
    print('d',d,'letters',h,'weight',wt,'columns',len(X),'rank mod',prime,r,
          'rows met',len(set().union(*cols)),flush=True)

if __name__=='__main__':
    for d,h in [(2,3),(3,3),(4,3),(5,3),(3,4),(4,4)]:
        check(d,h)
