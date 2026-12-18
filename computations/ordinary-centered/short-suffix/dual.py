"""Exact rational comparison of two determinants, including confluent centers."""
from fractions import Fraction as Q
from math import factorial as fac, prod
from collections import defaultdict

def parts(n,top=None):
    if n==0:
        yield ()
    else:
        for i in range(1,min(n,n if top is None else top)+1):
            for tail in parts(n-i,i):
                yield (i,)+tail

def det(rows):
    rows=[list(map(Q,row)) for row in rows]
    y=Q(1)
    for i,row in enumerate(rows):
        if not row[i]:
            j=next((j for j in range(i+1,len(rows)) if rows[j][i]),None)
            if j is None: return Q(0)
            rows[i],rows[j]=rows[j],row
            row=rows[i]
            y=-y
        y*=row[i]
        for nxt in rows[i+1:]:
            if nxt[i]:
                t=nxt[i]/row[i]
                for j in range(i+1,len(rows)): nxt[j]-=t*row[j]
    return y

def direct(nu,centers,inv=False):
    # Complete specialization from exp(t) times the cross factors
    n=len(nu)
    N=sum(nu)
    h=[Q(1,fac(i)) for i in range(N+1)]
    for c in centers:
        if inv:
            for i in range(1,N+1): h[i]+=h[i-1]/c
        else:
            for i in range(N,0,-1): h[i]-=h[i-1]/c
    beta=[v+n-i-1 for i,v in enumerate(nu)]
    den=Q(prod(x-y for i,x in enumerate(beta) for y in beta[i+1:]),
          prod(map(fac,beta)))
    return det([[h[v-i+j] if v-i+j>=0 else 0 for j in range(n)]
                for i,v in enumerate(nu)])/den

def apply_op(nu,k):
    g={k:1}
    for v in reversed(nu):
        h=defaultdict(int,g)
        for r,w in g.items(): h[r-1]+=(r-v)*w
        g=h
    return g

def jet(g,c,q):
    return sum(w*prod(range(r-q+1,r+1))*Q(c)**(r-q)
               for r,w in g.items() if w)/fac(q)

def dual(nu,centers):
    n=len(centers)
    pairs=[(Q(c),centers[:i].count(c)) for i,c in enumerate(centers)]
    def ev(shape):
        columns=[apply_op(shape,k) for k in range(n)]
        return det([[jet(p,c,q) for p in columns] for c,q in pairs])
    return ev(nu)/ev(())

def horizontal(nu):
    # Compare each coefficient of the inverse factor with h_j(nu)
    h=[1]+[0]*sum(nu)
    for v in nu:
        for j in range(1,len(h)): h[j]+=v*h[j-1]
    tr=tuple(sum(x>=j for x in nu) for j in range(1,max(nu,default=0)+1))
    e=apply_op(tr,0)
    assert all(0<=(-1)**j*e.get(-j,0)<=x for j,x in enumerate(h))
    assert direct(nu,(13,),True)==dual(tr,(-13,))
    return len(h)

if __name__=='__main__':
    centers=[(),(13,),(-8,9),(7,7),(5,6,5),(2,3,2,2),(Q(37,3),)*4]
    n=t=w=0
    for size in range(12):
        for nu in parts(size):
            n+=1
            w+=horizontal(nu)
            for c in centers:
                a=direct(nu,c)
                b=dual(nu,c)
                assert a==b,(nu,c,a,b)
                t+=1
    print(n,'shapes through size 11,',t,'equalities of determinants,',
          w,'inverse coefficient bounds')
    for nu in [(9,)*4,(11,7,5,2,2,1,1),(2,)*19+(1,)*20,(1,)*47]:
        w=horizontal(nu)
        for c in [(101,101,102),(101,)*5]:
            assert direct(nu,c)==dual(nu,c)
    print('4 additional shapes through height 47 passed both checks')
    print('determinant / leading product at four repeated centers U')
    for U in [64,256,1024,4096,16384]:
        nu=(U//2,U//2,U//3)+(2,)*int(U**0.6)
        roots=(U,)*4
        val=dual(nu,roots)
        r=prod(Q(U-x,U) for x in nu)**4
        print('U',U,'rows',len(nu),'ratio',format(float(val/r),'.9f'))

