"""Test the extra degree of separation after imposing positivity at the independent sites."""
from collections import Counter
from itertools import product
from math import comb
from steps import cache
from quotient import Eliminate

@cache
def weak(d,n):
    if n==1:return ((d,),)
    return tuple((a,)+z for a in range(d+1) for z in weak(d-a,n-1))

@cache
def power(d):
    return [(z,comb(d,z[0])*comb(d-z[0],z[1])) for z in weak(d,3)]

def check(N,y):
    d=2*N-1
    # Use x_4 = sum x_i and y_4 = sum y_i as two new coordinates,
    # with sites one and two completing the coordinate system.
    low=Eliminate()
    positive=Eliminate()
    count=0
    for x in weak(d-y,3):
        for z in weak(y,3):
            if x[2]+z[2]<N:continue
            count+=1
            row=Counter()
            for u,a in power(x[2]):
                xx=(x[0]+u[0],x[1]+u[1],u[2])
                for v,b in power(z[2]):
                    yy=(z[0]+v[0],z[1]+v[1],v[2])
                    sizes=[i+j for i,j in zip(xx,yy)]
                    if max(sizes)<N or min(sizes)==0:
                        row[xx+yy]+=a*b
            positive.add(row)
            low.add({m:c for m,c in row.items()
                     if max(h+k for h,k in zip(m[:3],m[3:]))<N})
    defect=count-len(low.rows)
    remains=count-len(positive.rows)
    assert remains==0 and defect==N,(N,y,defect,remains)
    print(N,y,count,defect,remains,flush=True)

if __name__=='__main__':
    print('N second-weight columns unconditioned-kernel positive-kernel')
    for N in range(2,8):
        for y in range(N if N<=5 else 3):check(N,y)
