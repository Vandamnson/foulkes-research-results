"""Check the adjacent family by the two finite products and by independent cycle traces."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'common-roots'))
from full import ordinary
from cluster import parts
from math import comb
assert __debug__


def gaussian(d,n,k):
    assert 0<=k<=n
    v=[1]+[0]*d
    for i in range(1,k+1):
        for j in range(i,d+1):
            v[j]+=v[j-i]
        u=n-k+i
        for j in range(d,u-1,-1):
            v[j]-=v[j-u]
    return v


def product(v,w):
    return [sum(v[j]*w[k-j] for j in range(k+1)) for k in range(len(v))]


def endpoint(m,n,f):
    a=2*m+2
    # m multisets of positive lateral degree one after exterior Cauchy,
    # pure exterior subset and the remaining scalar multiset.
    part=gaussian(m,f+m-2,m)
    pure=gaussian(m,f,m+2)
    free=gaussian(m,f+n-a,n-a)
    v=product(product(part,pure),free)
    return [x-y for x,y in zip(v,[0]+v)]


def main():
    count=full=0
    p=[1]+[0]*119
    for i in range(1,120):
        for j in range(i,120):
            p[j]+=p[j-i]
    assert all(p[j]==len(list(parts(j))) for j in range(20))
    pairs=product(p,p)
    for m in range(1,121):
        a=2*m+2
        x=endpoint(m,a,a+1)
        y=endpoint(m,a+1,a)
        assert [v-u for u,v in zip(x,y)]==[0]+pairs[:m]
        count+=m+1
        assert a*(a+1)-3*m>=2*(1+comb(m+2,2)+m)
        if m<=4:
            tail=(2,)*m+(1,)*m
            for n,f,row in ((a,a+1,x),(a+1,a,y)):
                trace=ordinary(n,f,tail)
                for E in range(m+1):
                    B=1+comb(m+2,2)+E
                    assert row[E]==trace[B]-trace[B-1]
                    full+=1
        if m in (1,2,4,10,30,60,120):
            print("m a E S T gap",m,a,m,x[m],y[m],y[m]-x[m])
    print("finite product differences",count,"cycle trace multiplicities",full)


if __name__=="__main__":
    main()
