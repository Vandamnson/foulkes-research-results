"""Polynomial certificates for short Gaussian indices."""
import sys
sys.path.insert(0,"../odd-exterior")
from gaussian import G
sys.path.insert(0,'../binary-concavity')
from narrow import *
from functools import cache
def run(m):
    poly=polynomial_part(m)
    err=envelope(m,poly)
    def coeff(r):
        return sum(a*r**j for j,a in enumerate(poly))
    @cache
    def extra(s,q):
        return max([F(0)]+[abs(coeff(-j)) for j in range(1,s+q+1)])
    @cache
    def lower(x,y,ref=False):
        # k=x+2 <= n+20, y=n+20-k
        n=x+y-18
        k=x+2 if not ref else x+2*y+2
        K=F(m*n-k+2,2)
        total=0
        for i in range((m+1)//2):
            if ref and 2*i==m-1:continue
            for subset in combinations(range(1,m+1),i):
                s=sum(subset)
                q=9 if 2*i==m-1 else (18 if ref and 2*i==m-2 else 0)
                u=K-i*n-s
                assert u>=-q-s
                total-=(-1)**i*value(poly,u)+value(err,u+2*(s+q))+extra(s,q)
        return total
    base={5:256,6:384,7:128,8:128}[m]
    for x,y in ((base,0),(0,base)):
        for kind in (0,1):
            out=[[lower(x+i,y+j)+kind*lower(x+i,y+j,True) for j in range(m-2)] for i in range(m-2)]
            assert out[0][0]>0
            for i in range(m-2):
                for j in range(m-2-i):
                    assert difference(out,i,j)>=0
    count=0
    for n in range(110-m,2*base-18):
        g=G(n,m)
        def mu(w):
            j=(m*n-w)//2
            return g[j]-g[j-1]
        def inc(w):return mu(w)-mu(w-2)
        h=n+20
        for k in range(2+n*m%2,h+1,2):
            assert inc(k)>=0 and inc(k)+inc(2*h-k)>=0,(m,n,k,inc(k),inc(2*h-k))
            count+=1
        G.cache_clear()
    print("width",m,"quadrants",base,"finite pairs",count)
for m in range(5,9):run(m)
