"""Uniform second-difference bounds for small-index Gaussians."""
from itertools import combinations
from math import comb,lcm
from functools import cache
import sys
sys.path.insert(0,"../binary-concavity")
from narrow import polynomial_part,envelope
assert __debug__

CONSTANTS={5:(105,90,157),6:(80,77,134),7:(78,55,93),8:(64,45,82)}
CUT=1100

def finite(m,stop):
    a,b,c=CONSTANTS[m]
    total=0
    for N in range(109,stop):
        d=m*(N-m)
        f=[1,-2,1]+[0]*(d//2)
        for j in range(1,m+1):
            for k in range(j,len(f)):f[k]+=f[k-j]
            t=N+1-j
            for k in range(len(f)-1,t-1,-1):f[k]-=f[k-t]
        dim=comb(N,m)
        for i in range(d//2+2):
            z=d+2-2*i
            assert z>=0
            val=-100*f[i]*N**3
            assert abs(val)<=c*dim,(m,N,z,'upper')
            assert val*N*N>=(a*N*N-b*z*z)*dim,(m,N,z,'lower')
            total+=1
    return total

@cache
def lists(m):
    principal=polynomial_part(m)
    error=envelope(m,principal)
    den=lcm(*(x.denominator for x in principal+error))
    scope=m*(m-1)//2
    short=[1,-2,1]+[0]*(scope-2)
    for j in range(1,m+1):
        for k in range(j,len(short)):short[k]+=short[k-j]
    for k in range(1,len(short)):short[k]=max(short[k-1],abs(short[k]))
    rows=[]
    for i in range(m+1):
        counts=[sum(s) for s in combinations(range(m),i)]
        rows.append((i,counts))
    return ([int(den*x) for x in principal],[int(den*x) for x in error],
            den,short,rows)

@cache
def power(a,b,h,degree):
    # (a+b*x)^h (1+x)^(degree-h).
    return [sum(comb(h,j)*a**(h-j)*b**j*comb(degree-h,k-j)
                for j in range(min(h,k)+1)) for k in range(degree+1)]

def strip(m,N,index,base):
    # j/N runs from index/base to (index+1)/base.
    a,b,c=CONSTANTS[m]
    principal,error,den,short,rows=lists(m)
    d=m-3
    output=[0]*(d+1)
    cost=0
    for i,counts in rows:
        if i*base>index:
            if i*base==index+1:cost+=den*base**d*sum(short[s] for s in counts)
            else:assert (i*base-index-1)*N>base*max(counts)
            continue
        for s in counts:
            lo=N*(index-i*base)+s*base
            hi=lo+N
            cost+=sum(x*hi**h*base**(d-h) for h,x in enumerate(error))
            for h,y in enumerate(principal):
                val=(-1)**(i+1)*y*base**(d-h)
                row=power(lo,hi,h,d)
                for k,w in enumerate(row):output[k]+=w*val
    scalar=comb(N,m)*den*base**d
    center=N*(m*base-2*index)+(2-m*m)*base
    square=power(center,center-2*N,2,d)
    values=[]
    for k,num in enumerate(output):
        t=comb(d,k)
        values.extend([c*scalar*t+sign*100*N**3*num-100*N**3*cost*t for sign in (-1,1)])
        values.append(100*N**5*(num-cost*t)-a*scalar*N*N*t+b*(scalar//base**2)*square[k])
    return values

def infinite(m,start,base=8):
    count=0
    for j in range(base*m//2):
        polys=[strip(m,start+i,j,base) for i in range(m+3)]
        for k in range(m+3):
            if min(polys[0])<0:return 'failure',j,k,[i for i,v in enumerate(polys[0]) if v<0]
            count+=len(polys[0])
            polys=[[y-x for x,y in zip(A,B)] for A,B in zip(polys,polys[1:])]
        power.cache_clear()
    return count

if __name__=="__main__":
    for m in range(5,9):
        result=infinite(m,CUT)
        print("index",m,"bounds",CONSTANTS[m],"finite",finite(m,CUT),"differences",result)
        assert type(result) is int
