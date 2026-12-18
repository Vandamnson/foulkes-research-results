"""Numerical strip choices and integer rounding in both count cases."""
from math import log,exp,log1p,ceil,sqrt,prod
from itertools import product,combinations_with_replacement
assert __debug__


def rho(mu,d):
    return tuple(max(v,min(u,d)) for u,v in zip(mu,mu[1:]+(0,)))


def finite():
    tests=0
    for t in range(2,5):
        for seq in combinations_with_replacement(range(1,9),t):
            mu=seq[::-1]
            capacities=[u-v for u,v in zip(mu,mu[1:]+(0,))]
            for n in range(1,mu[0]+1):
                D=mu[0]-n
                for v in range(1,n+1):
                    now=rho(mu,D+v)
                    assert now[0]*now[1]>=mu[1]*(D+v)
                    diff=[x-y for x,y in zip(now,rho(mu,D+v-1))]
                    assert sum(diff)==1 and max(diff)==1 and min(diff)>=0
                    assert now[diff.index(1)]>=v
                    price=[1+2*i for i in range(t)]
                    low=min(p for p,h in zip(price,now) if h<=D+v)
                    for deletion in product(*(range(u+1) for u in capacities)):
                        if sum(deletion)<n:continue
                        cost=sum(p*(h-x+r) for p,h,x,r in zip(price,now,mu,deletion))
                        assert cost>=low*v
                        tests+=1
    print('Exact greedy comparisons with competing strips',tests)


def gradient(p,xi):
    t=len(p)
    h=[[0.]*t for _ in p]
    E=[0.]*t
    g=V=0.
    cutoff=ceil(55/(xi+2*min(p)))
    for l in range(1,cutoff+1):
        w=[exp(-u*l) for u in p]
        y=[u/(1-u) for u in w]
        A=prod(1+i for i in y)
        z=exp(-xi*l)
        m=z*(A-1-sum(w))
        g+=m
        V+=l*m
        for i in range(t):
            E[i]+=z*(A*y[i]-w[i])
            h[i][i]+=l*z*(A*y[i]*(1+y[i])-w[i])
            for j in range(t):
                h[i][j]+=l*z*A*y[i]*y[j]
    return E,h,g,sqrt(V)


def lin(H,v):
    # positive definite
    a=[list(row)+[x] for row,x in zip(H,v)]
    for i,r in enumerate(a):
        assert r[i]>0
        denom=r[i]
        for j in range(len(r)):r[j]/=denom
        for k,other in enumerate(a):
            if k==i:continue
            fac=other[i]
            for j in range(len(r)):other[j]-=fac*r[j]
    return [row[-1] for row in a]


def spatial(mu,xi):
    target=[x+len(mu)-1-i for i,x in enumerate(mu)]
    lo,hi=0.,sum(target)+1.
    for _ in range(60):
        m=(lo+hi)/2
        if exp(-xi)*prod(1+x/m for x in target)>m:lo=m
        else:hi=m
    p=[log1p(m/x) for x in target]
    for _ in range(70):
        E,h,g,V=gradient(p,xi)
        residual=[x-y for x,y in zip(E,target)]
        if max(abs(x)/y for x,y in zip(residual,target))<5.e-11:
            return p,g,V
        dx=lin(h,residual)
        scale=min([1.]+[-.6*x/y for x,y in zip(p,dx) if y<0])
        p=[x+scale*y for x,y in zip(p,dx)]
    raise ArithmeticError((mu,xi,p))


def select(a,mu):
    n=a+1
    D=mu[0]-n
    def at(u):
        shape=rho(mu,D+u)
        xi=a**.002/(sqrt(u)+shape[0]/u)
        return spatial(shape,xi)[1]-u,xi
    high,xi=at(n)
    if high<=0:
        case='I'
        l,r=a**.2,n
        assert at(l)[0]>0
        for _ in range(42):
            v=(l+r)/2.
            err,xi=at(v)
            if err>0:l=v
            else:r=v
        v=ceil(v)
    else:
        case='II'
        l,r=xi,xi+1.
        while spatial(mu,r)[1]>n:r*=2
        for _ in range(42):
            xi=(l+r)/2.
            if spatial(mu,xi)[1]>n:l=xi
            else:r=xi
        v=n
    shape=rho(mu,D+v)
    p,g,V=spatial(shape,xi)
    gain=sum(c*(i-j) for c,i,j in zip(p,shape,rho(mu,D)))
    assert all(u<w for u,w in zip(p,p[1:]))
    assert (v-1-len(mu))*a>=sum(mu)+mu[0]
    assert gain>=v*min(c for c,i in zip(p,shape) if i<=D+v)-1.e-9
    assert abs(g-v)<V
    if case=="II":assert abs(g-v)/V<1.e-8
    print(a,mu,case,v,'xi %.6g  normalized count error %s  cost gain %.5g'%
          (xi,format(abs(g-v)/V,'.3g') if case=='I' else '<1e-8',gain))
    return case


if __name__=='__main__':
    finite()
    runs=[(400,(401,401)),(900,(901,730,505,1)),(800,(1700,190,140,7,1)),
          (600,(5000,5000,1800,7)),(1000,(25000,16500,14000,13000,50,2)),
          (3000,(8000,569,100,8,8)),(2500,(44000,40000,40000,500))]
    assert {select(a,mu) for a,mu in runs}=={'I','II'}

