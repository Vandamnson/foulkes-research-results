"""Check the differential identities over Z on generic alternating powers.

Row i holds the power of the signed determinant of linear forms omitting i,
then the powers of that linear form at the old slots and at u. Apply the
operators to a single ordered product, then alternate the linear forms by
sorting rows with the determinant sign. No interpolation or numerical ranks.
"""
from collections import defaultdict
from itertools import product
from math import prod

def sign(a):
    return (-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])

def combine(*terms):
    out=defaultdict(int)
    for c,poly in terms:
        for z,v in poly.items():
            out[z]+=c*v
    return {z:v for z,v in out.items() if v}

def normalize(f):
    out=defaultdict(int)
    for z,v in f.items():
        if sum(r[0] for r in z)%2==0:
            if len(set(z))<len(z): continue
            v*=sign(z)
        out[tuple(sorted(z))]+=v
    return {z:v for z,v in out.items() if v}

def swap(i,j,f):
    a=list(range(len(next(iter(f)))+2)) if f else []
    if not a:return {}
    a[i+1],a[j+1]=a[j+1],a[i+1]
    return {tuple(tuple(r[t] for t in a) for r in z):v for z,v in f.items()}

def E(i,j,f):
    out=defaultdict(int)
    for z,v in f.items():
        for k,r in enumerate(z):
            if r[j+1]:
                q=list(r)
                q[j+1]-=1
                q[i+1]+=1
                out[z[:k]+(tuple(q),)+z[k+1:]]+=v*r[j+1]
    return dict(out)

def minor(cols,sgn,f):
    out=defaultdict(int)
    for z,v in f.items():
        n=len(z)
        assert len(cols)==n-1
        labels=[[i for i,r in enumerate(z) if r[j+1]] for j in cols]
        for pick in product(*labels):
            if len(set(pick))!=n-1:continue
            k,=set(range(n)).difference(pick)
            c=v*sgn*sign((k,)+pick)*prod(z[i][j+1] for i,j in zip(pick,cols))
            q=[list(r) for r in z]
            q[k][0]+=1
            for i,j in zip(pick,cols):
                q[i][j+1]-=1
            out[tuple(tuple(r) for r in q)]+=c
    return {z:v for z,v in out.items() if v}

def check(n,h,p,a):
    u=n
    old=tuple(range(n))
    F={tuple(tuple([0]+[n*int(i==j) for j in range(n+1)]) for i in old):1}
    def omit(*indices):return tuple(j for j in old if j not in indices)
    def D(f,*skip):
        for j in omit(*skip):
            f=E(u,j,f)
        return f
    def P(i,f):return minor(omit(i),(-1)**i,f)
    def edge(i,j,f):
        return minor(tuple(u if x==j else x for x in omit(i)),(-1)**i,f)
    B=combine((1,D(F)),*((1,swap(u,i,D(F,i))) for i in old))
    H=P(h,P(h,F))
    T=D(H,h)
    assert normalize(P(h,P(h,B)))==normalize(combine((1,E(u,h,T)),(1,swap(u,h,T))))
    Z=omit(h,p)
    c=(-1)**h*sign((p,)+Z)
    def R(i,f):return minor((i,)+Z,c,f)
    assert R(p,F)==P(h,F)
    assert R(h,F)==combine((-1,P(p,F)))
    A=R(h,H)
    W=D(A,h,p)
    U=D(P(h,H),h,p)
    assert R(u,T)==U
    assert R(h,E(h,u,T))==combine((1,E(h,u,E(u,p,W))),(1,U))
    v=combine((1,E(u,h,W)),(1,swap(u,h,W)))
    assert normalize(R(h,R(p,R(u,B))))==normalize(combine((1,v),(-1,swap(h,p,v))))
    # The one-free-slot relation before specializing to the kernel.
    pa=edge(p,a,E(h,u,T))
    v=E(h,u,E(u,p,D(P(p,H),h,p,a)))
    assert normalize(pa)==normalize(combine((1,v),(-1,swap(p,a,v))))
    # The squarefree move before dropping terms with a repeated omission.
    r,=omit(h,p,a)[:1]
    main=P(h,P(p,edge(r,a,D(F))))
    first=D(P(h,P(p,P(r,F))),a)
    second=D(P(h,P(p,P(a,F))),r)
    assert main==combine((1,first),(-1,second))
    return 7

for n in range(5,10):
    choices=[(0,1,2),(n-1,0,n-2),(1,n-2,0),(n-2,n-1,1)]
    print('n',n,'identities',sum(check(n,*triple) for triple in choices))
