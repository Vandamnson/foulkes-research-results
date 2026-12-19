"""Relations among fifth-site powers mod the first four, by binary monomial expansion."""
from functools import cache
from itertools import product
from math import factorial,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'sparse-increments'))
from quotient import Eliminate,P

@cache
def splits(n,m=4):
    if m==1:return ((n,),)
    return tuple((i,)+v for i in range(n+1) for v in splits(n-i,m-1))

@cache
def multinomial(d):
    return tuple((e,factorial(d)//prod(map(factorial,e))) for e in splits(d))

def test(N,d,y):
    # The last independent vector is replaced by minus the fifth one.
    # Powers involving that vector are expanded back modulo the first four.
    # The sign is constant on each input row and can be omitted.
    dim=pair=0
    out=Eliminate()
    labels={}
    for a,b in product(splits(d-y),splits(y)):
        if a[3]+b[3]<N:continue
        dim+=1
        pair+=a[0]+b[0]>=N
        if max(a[i]+b[i] for i in range(3))>=N:continue
        row={}
        for u,co in multinomial(a[3]):
            xx=(a[0]+u[0],a[1]+u[1],a[2]+u[2],u[3])
            if max(xx)>=N:continue
            for v,cy in multinomial(b[3]):
                yy=(b[0]+v[0],b[1]+v[1],b[2]+v[2],v[3])
                if max(i+j for i,j in zip(xx,yy))>=N:continue
                row[labels.setdefault(xx+yy,len(labels))]=co*cy
        out.add(row)
    assert dim-len(out.rows)==4*pair,(N,d,y,dim,len(out.rows),pair)
    print(N,d,y,dim,pair,len(out.rows),flush=True)

if __name__=='__main__':
    print('prime',P)
    print('N degree y single pair rank-mod-four')
    for N in range(6,10):
        for d in range(2*N-1,2*N+2):
            for y in range(2+(N==6)):test(N,d,y)
