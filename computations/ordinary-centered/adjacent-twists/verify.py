"""Residue certificates for the small exterior powers at all x >= 129."""
from functools import cache
from itertools import product
from collections import Counter

LIMIT=129
PERIOD=24
stats=Counter()

@cache
def parts(n,m):
    if m<0:return 0
    if n==2:return int(m%2==0)
    return parts(n-1,m)+parts(n,m-n)

def c(n,P,e):
    if (n*P-e)%2:return 0
    k=(n*P-e)//2
    return parts(n,k)-sum(parts(n,k-P-i) for i in range(1,n+1))

def z(x,j,r):
    L=2*x+1
    return c(j,L-j,2*r)-c(j-1,L-j+1,2*r)

def interval(F):
    for r in range(PERIOD):
        a,b,d=(F(LIMIT+r+PERIOD*i) for i in range(3))
        assert min(a,b-a,d-2*b+a)>=0,(r,a,b,d)
        stats['univariate']+=1

def quadrant(F,u0,v0):
    # The domain is covered by translated quadrants on each residue lattice.
    for u,v in product(range(u0,u0+PERIOD),range(v0,v0+PERIOD)):
        count=max(0,(LIMIT-u-v+PERIOD-1)//PERIOD)
        for i in range(count+1):
            a,b=u+i*PERIOD,v+(count-i)*PERIOD
            x=F(a,b)
            y=F(a+PERIOD,b)
            w=F(a,b+PERIOD)
            differences=(x,y-x,w-x,F(a+2*PERIOD,b)-2*y+x,
                         F(a,b+2*PERIOD)-2*w+x,
                         F(a+PERIOD,b+PERIOD)-y-w+x)
            assert min(differences)>=0,(a,b,differences)
            stats['bivariate']+=1

def exterior():
    for j in (3,4):
        interval(lambda x:z(x,j,1)+1)
        for a in (0,2):
            interval(lambda x:z(x,j,a))
            interval(lambda x:z(x,j,a)+z(x,j,1))
        for a in (18,19):
            interval(lambda x:z(x,j,a)-1)
        for q in range(j-1):
            u0=2 if q==0 else 0
            v0=(j-1)*(j-2)//2 if q==j-2 else 1
            quadrant(lambda u,v:z(u+v,j,q*(u+v)+u),u0,v0)

def products():
    for n in (2,3,4):
        for k in range(n-1):
            def g(x,j,e):return c(n,3*x+2-j+k,e)
            for j in (3,4):
                interval(lambda x:g(x,j,36)+g(x,j,38)-g(x,j,0)-g(x,j,2))
            interval(lambda x:g(x,2,4)-g(x,2,0))
            if n>=3:
                interval(lambda x:g(x,2,2*x-2)+g(x,2,2*x+2)-g(x,2,2*x))
                interval(lambda x:g(x,1,2*x)-g(x,1,0))
                def lower(e,v):
                    x=e+v
                    return g(x,1,2*x-e)+g(x,1,2*x-e+2)-g(x,1,e)
                quadrant(lower,1,1)

if __name__=="__main__":
    exterior()
    print("exterior lower bounds",dict(stats))
    stats.clear()
    products()
    print("small Gaussian indices",dict(stats))
