"""Reassemble the binary comparison in both bases."""
from signs import *

def same(a,b):
    assert not any(add(a,b,-1))

def section(i,k,d,q):
    n=i+k
    N=n+d-1
    def factor(j):
        if j>=2:return E(j-2,i)
        return B((-1)**i*(1 if j else i+1))
    return combine((prod(B(q+1-j),E(n,j),G(k,d+j),factor(j)),(-1)**(q-j))
                   for j in range(q+1))

def target(n,x,y):
    return mul(B(3),add(add(mul(B(n-1),D(n,x+1,y+1,n-3)),
                            D(n,x+1,y+1,n-2),-1),
                        D(n+1,x,y,n-1)))

def assembly(n,x,y):
    v=()
    d=x+y
    for i in range(1,n):
        k=n-i
        ts=T(i,x+1,y+1)
        t=T(i,x,y)
        same(ts,combine(((T(i-1,x,y),1),(T(i+1,x,y),1),
                         (prod(add(B(d+2),B(d),-1),t),1))))
        R=add(prod(B(d),t),T(i+1,x,y),-1)
        parts=(prod(P(i,k,d),ts) if k>=3 else (),prod(C(i,k,d),t),prod(W(i,k,d),R))
        for item in parts:
            check(item)
            v=add(v,item)
    return v

def run():
    count=terms=0
    for n in range(5,14):
        for d in range(1,18,2):
            for x in range((d+1)//2):
                same(assembly(n,x,d-x),target(n,x,d-x))
                count+=1
            for i in range(1,n-2):
                k=n-i
                same(ideal(i,k,d),section(i,k,d,n-2))
                same(P(i,k,d),combine(((ideal(i,k,d),1),
                    (prod(B(2),section(i,k,d,n-3)),1),
                    (prod(B(n-3),E(n-3,i),G(k,n+d-1)),1))))
                terms+=1
    print("site comparisons",count,"section identities",terms)

if __name__=="__main__":
    run()
