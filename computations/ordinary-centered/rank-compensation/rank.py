"""Check the first-moment criterion in the binomial basis."""
from itertools import combinations, product
from functools import cache
from collections import Counter
from math import comb, prod

def tail(u,v,w,f):
    m=u+v+w+f
    return m,m-f,u+v,u

def size(mu,n):
    if mu[0]>n:return 0
    v=prod((n+i-j) for i,x in enumerate(mu) for j in range(x))
    w=prod(x-j+sum(y>j for y in mu[i+1:]) for i,x in enumerate(mu) for j in range(x))
    assert v%w==0
    return v//w

@cache
def rank(mu,s):
    return sum((-1)**j*comb(s,j)*size(mu,s-2-j) for j in range(s-mu[0]-1))

def strips(mu):
    for e in product(range(2),repeat=4):
        tau=tuple(a-b for a,b in zip(mu,e))
        if sum(e) and tau==tuple(sorted(tau,reverse=True)):
            yield sum(e),tau

def actual(mu,s):
    R=rank(mu,s)
    T=total=0
    for j,tau in strips(mu):
        b=rank(tau,s-1)
        total+=b
        T-=(j-1)*b
        if j%2==0:T+=(s-1)*(b+rank(tau,s-2))
    assert total==R>0
    return 2*T-7*R

def vand(x):
    return prod(i-j for i,j in combinations(x,2))

def sample(h,d,v,w,f,b):
    m,l,n,u=tail(d+2,v,w,f)
    A=(m+3,l+2,n+1,u)
    s=m+2+b+h
    F=[[0]*5 for _ in range(h+1)]
    for e in product(range(2),repeat=4):
        if sum(e)==0:continue
        val=vand(tuple(ai-z for ai,z in zip(A,e)))*prod(ai for ai,z in zip(A,e) if z)
        if not val:continue
        for i in range(h+1):
            F[i][sum(e)]+=prod(s+1-i-ai for ai,z in zip(A,e) if not z)*val

    def diff(j,prev):
        r=h-prev
        return (h if prev else 1)*sum((-1)**i*comb(r,i)*F[i+prev][j]
                                        for i in range(r+1))
    R=sum(diff(j,0) for j in range(1,5))
    T=sum((s-1)*diff(j,0)+diff(j,1) for j in (2,4))-sum(
                     (j-1)*diff(j,0) for j in range(2,5))
    value,rem=divmod(2*T-7*R,vand(A))
    assert not rem
    return value

def polynomial(h):
    d=5-h
    ys={a:sample(h,*a) for a in product(range(d+1),repeat=5) if sum(a)<=d}
    for i in range(5):
        ys={a:sum((-1)**(a[i]-j)*comb(a[i],j)*ys[a[:i]+(j,)+a[i+1:]]
                  for j in range(a[i]+1)) for a in ys}
    return {k:v for k,v in ys.items() if v}

def shift(p,i,a,fixed=False):
    q=Counter()
    for mon,n in p.items():
        for b in range(1 if fixed else mon[i]+1):
            q[mon[:i]+(b,)+mon[i+1:]]+=n*comb(a,mon[i]-b)
    return {k:v for k,v in q.items() if v}

def good(p):
    return all(n>=0 for n in p.values())

def search(p,h,pt,cases,rays,variables=(0,2,3,4,1)):
    if good(p):return
    if not variables:
        d,v,w,f,b=pt
        cases.add((d+2,v,w,f,b+h))
        return
    i=variables[0]
    if len(variables)==1 and p[max(p)]<0:
        d,_,w,f,b=pt
        rays.add((d+2,w,f,b+h))
        return
    for j in range(1000):
        if good(shift(p,i,j)):return
        search(shift(p,i,j,True),h,pt[:i]+(j,)+pt[i+1:],cases,rays,variables[1:])
    raise AssertionError((h,pt,i))

def relevant(u,v,w,f,k):
    m=u+v+w+f
    s=m+k+2
    p=4*u+3*v+2*w+f
    if (v+f)%2 or s<11 or s>p:return False
    if p>3*s-3:return False
    if w>u and (f>=1 or k+2<w-u):return False
    if f>=3 and w+f>=u+2:return False
    if f==0 and (k,u-w) in ((1,1),(2,3)):return False
    return True

def exceptions():
    cases=set()
    rays=set()
    for h in range(4):
        p=polynomial(h)
        search(p,h,(0,)*5,cases,rays)
    print("candidate finite cases",len(cases),"rays",len(rays))
    print("rays",sorted(rays))
    finite=set()
    for u,v,w,f,k in cases:
        if (u,w,f,k) in rays or not relevant(u,v,w,f,k):continue
        mu=tail(u,v,w,f)
        if actual(mu,mu[0]+2+k)<0:finite.add((u,v,w,f,k))
    print("finite below threshold",len(finite))
    for u in (2,3):
        for v in range(4-u):
            for w in range(u+5):
                for f in range(5):
                    for k in range(3):
                        z=(u,v,w,f,k)
                        if relevant(*z) and (u,w,f,k) not in rays:finite.add(z)
    print("all finite",len(finite))
    return sorted(finite),sorted(rays)

def correction():
    count=0
    exact=[]
    for s in range(11,129):
        for u in range(2,(s-3)//2+1):
            w=s-3-2*u
            mu=tail(u,0,w,0)
            m=mu[0]
            lo=comb(sum(mu)-m-2,u+1)*size(mu,m)
            if lo*(s-7)<8*s**3:
                exact.append((s,u,w))
                assert rank(mu,s)*(s-7)>=8*s**3
            count+=1
    print("corrections",count,"exact needed",exact)

if __name__=="__main__":
    correction()
    exceptions()
