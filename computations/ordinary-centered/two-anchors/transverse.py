"""Exact checks of the two transverse corrections in the mode algebra, using rational evaluations."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb
from collections import Counter
from random import Random
rng=Random(178)
def rint():
    return rng.randint(-7,7)

def transform(data,u,v,t=0):
    # [f(x,Y)] -> [f(x+t,Y+u+xv)], dropping constants.
    new={}
    for i,j,k in data:
        if (i,j,k)==(0,0,0):
            new[i,j,k]=0
            continue
        temp=0
        for a in range(i+1):
            if t==0 and a<i:continue
            for b in range(j+1):
                for c in range(k+1):
                    z=comb(i,a)*t**(i-a)*comb(j,b)*comb(k,c)
                    for l in range(j-b+1):
                        f=comb(j-b,l)*v[0]**l*u[0]**(j-b-l)
                        for h in range(k-c+1):
                            g=comb(k-c,h)*v[1]**h*u[1]**(k-c-h)
                            temp+=z*f*g*data[a+l+h,b,c]
        new[i,j,k]=temp
    return new

def slice_point(d):
    P=d[1,0,0]
    A=d[2,0,0]
    l=[d[0,1,0],d[0,0,1]]
    m=[d[1,1,0],d[1,0,1]]
    v=[-F(x,P) for x in l]
    u=[-F(y,P)-F(A,P)*x for x,y in zip(v,m)]
    return transform(d,u,v)

def minors(d,w):
    # Shape (w,w), with column alternation split between two sites.
    return sum((-1)**j*comb(w,j)*d[2,w-j,j]*d[1,j,w-j] for j in range(w+1))

def main():
    stats=Counter()
    for i in range(54):
        D=6
        P=(2,3,5,7,11)[i%5]
        d={j:rint() for j in product(range(D+1),repeat=3) if sum(j)<=D}
        d[0,0,0]=0
        d[1,0,0]=P
        c=slice_point(d)
        assert all(c[k]==0 for k in ((0,1,0),(0,0,1),(1,1,0),(1,0,1)))
        u,v=[rint(),rint()],[rint(),rint()]
        assert c==slice_point(transform(d,u,v))
        stats['transverse orbits']+=1
        t=rint()
        x=(0,0)
        assert slice_point(transform(d,x,x,t))==transform(c,x,x,t)
        stats['scalar translation on the slice']+=1
        for w in range(1,5):
            # A size-w row can require the whole 2w exponent in (7).
            value=c[2,w,0]
            assert (value*P**(2*w)).denominator==1
            stats['sharp row denominators']+=int((value*P**(2*w-1)).denominator!=1)
            alt=minors(c,w)
            assert (alt*P**(2*w)).denominator==1
            stats['two-row tests']+=1
            stats['sharp two-row denominators']+=int((alt*P**(2*w-1)).denominator!=1)
            stats['nonzero two-row inputs']+=int(alt!=0)
        # An input fixed by X modulo L0,L1 lifts to an actual X-invariant.
        assert c[0,2,0]==transform(c,x,x,t)[0,2,0]
        assert c[2,1,0]==transform(c,x,x,t)[2,1,0]
        stats['scalar fixed vectors']+=2
    print('Rational identities',dict(sorted(stats.items())))

if __name__=='__main__':main()

