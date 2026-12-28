"""Finite exterior decompositions and the Gaussian multiplicity tests."""
import sys
from collections import Counter
from math import comb
sys.path[:0]=["../two-column-splitting","../odd-exterior"]
from binomial import binomials, difference
from gaussian import G, mul, diff


def decompose(z,x,j):
    # Indices in this list are *half* the binary highest weights.
    a=z.copy()
    if (x,j) in ((5,5),(6,6)):
        for i,v in enumerate((-1,1,-1,1)):
            a[i]-=v
    neg=[(k,-c) for k,c in enumerate(a) if c<0]
    for k,c in neg:
        assert k+1<len(a)
        if k:
            a[k-1]-=c
        a[k]+=c
        a[k+1]-=c
        assert 2*k<=2*x or j==x
        assert 2*k<5*(2*x+2) or (2*k)%(2*x+2)!=0
    assert min(a)>=0, (x,j,neg)
    return neg


def exterior():
    tests=blocks=0
    for x in range(2,129):
        rows=binomials(2*x+1)
        next(rows)
        prev=next(rows)
        for j,w in enumerate(rows,2):
            z=difference(w,prev)
            prev=w
            blocks+=sum(b for k,b in decompose(z,x,j))
            tests+=1
    print("exterior decompositions",tests,"Q blocks",blocks,"T blocks",2)


def sweep(stop):
    # G(n,p) by the Gaussian Pascal recurrence, keeping a single row.
    old=[[1] for _ in range(stop+1)]
    for n in range(1,stop//2+1):
        new=[None]*n
        for p in range(n,stop+1-n):
            a,b=(old[p] if p==n else new[-1]),old[p]
            g=a[:p]+[v+w for v,w in zip(a[p:],b)]+b[max(0,len(a)-p):]
            assert len(g)==n*p+1 and sum(g)==comb(n+p,n)
            new.append(g)
            if n>=5:
                h=[1]+[v-w for v,w in zip(g[1:n*p//2+1],g)]
                assert min(h)>=0
                yield n,p,h[::-1]
        old=new


def certificate(h,n,p):
    parity=n*p%2
    if any(a>b for a,b in zip(h[:(p-parity)//2],h[1:])):return False
    if parity:return True
    return all(h[j]<=h[j-1]+h[j+1] for j in range(1,len(h)-1))


def check(n,p,bad):
    tests=0
    for x in range(1,min(128,(p-2)//2)+1):
        L=2*x+1
        t=p-L
        for i in range(max(1,t-n+2),min(t,x)+1):
            j=x+1-i
            h=mul(G(n,p),G(i,t-i))
            w=mul(h,diff(G(j,L-j),G(j-1,L-j+1)))
            failures=[(len(w)-1-2*k,w[k]-w[k-1])
                      for k in range(1,(len(w)+1)//2) if w[k]<w[k-1]]
            if failures:bad.append((x,t,i,n,failures))
            tests+=1
    return tests


def gaussian():
    tests=products=0
    pairs=[]
    bad=[]
    for n,p,h in sweep(279):
        tests+=1
        if not certificate(h,n,p):
            pairs.append((n,p))
            products+=check(n,p,bad)
            if n!=p:products+=check(p,n,bad)
    print("Gaussian pairs",tests,"outside sufficient test",len(pairs))
    print(pairs)
    print("direct products",products,"negative indices",bad)
    assert bad==[(2,1,1,n,[(0,-1)]) for n in (6,8)]


if __name__=="__main__":
    exterior()
    gaussian()
