"""Independent examples for the product inequality and sparse projections."""
from math import comb
from functools import cache
import sys
sys.path.insert(0,'../common-roots')
from cluster import G, hw, mul
assert __debug__

def products():
    # Sections of U_s times the line bundle of degree p on P(U_i).
    tests=0
    for i in range(3,30,2):
        for p in range(1,8):
            for s in range(p*i%2,4*i+5,2):
                a=hw(mul(G(i,p),G(1,s)))
                assert a.get(2*i+2,0)<=sum(a.get(u,0) for u in range(2*i,4*i+3,4))
                tests+=1
    print("products using only the orders in the proof",tests)

def projections(n,j,R):
    # Expand [x,y]^r x_1^(a-r) y_1^(n-r) after lowering by w.
    # A nonsingular minor modulo any modulus certifies independence over C.
    a=n-j
    M=1000003
    indices=[(2*l-1)*n//12 for l in range(1,7)]
    cols=sorted(n-i-b for i in indices for b in range(j+1))
    assert len(set(cols))==len(cols) and min(cols)>=0 and max(cols)<=a
    def binom(u,v):
        return comb(u,v)%M if 0<=v<=u else 0
    @cache
    def data(k):
        r=(a+n-k)//2
        return ([binom(a-r,b) for b in range(a-r+1)],
                [binom(n-r,b) for b in range(n-r+1)],
                [(-1)**b*binom(r,b) for b in range(r+1)])
    def entry(k,u,i):
        x,y,d=data(k)
        w=(k-u)//2
        return sum(x[b]*y[w-b]*d[i-b] for b in range(
            max(0,w+1-len(y),i+1-len(d)),min(w+1,len(x),i+1)))%M
    total=0
    for u in range(-R-7,R+8):
        if (u-j)%2:continue
        active=[i for i in cols if 0<=(a+n-u)//2-i<=n]
        pivots={}
        for k in range(14+j%2,2*R-13,2):
            if k<abs(u):continue
            row=[entry(k,u,i) for i in active]
            for idx,v in enumerate(row):
                if v==0:continue
                if idx in pivots:
                    pivot=pivots[idx]
                    for l in range(idx,len(row)):row[l]=(row[l]-v*pivot[l])%M
                else:
                    b=pow(v,-1,M)
                    pivots[idx]=[v0*b%M for v0 in row]
                    break
            if len(pivots)==len(active):break
        assert len(pivots)==len(active),(n,j,u,len(pivots),len(active))
        total+=len(active)
    for b in range(j+1):
        assert all(any(abs(2*(i-d)+2*b-j)<=R+7 for i in indices) for d in range(n+1))
    print("R",R,"n",n,"degree",j,"independent columns over all weights",total)

if __name__=='__main__':
    products()
    for n in (112,665,666):
        for j in range(3):projections(n,j,108)
