"""Numerical central signed errors. Compute all cumulants by rational arithmetic."""
from fractions import Fraction as Q
from math import fsum,log1p,pi,sqrt,exp
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'conditional-moments'))
from precision import steps,cumulants
assert __debug__


def changes(n,k):
    # Child mean is exactly d on the central level. Compute shifted power
    # sums at rank n-1 for all central children by altering two entries.
    m=n-1
    d=3*k
    p20=Q(m*(m*m-1),12)
    p40=Q(m*(m*m-1)*(3*m*m-7),240)
    base={2:p20+m*d*d,3:-3*d*p20-m*d**3,4:p40+6*d*d*p20+m*d**4}
    x=[2*n]*k+[n]*k
    for i,h in enumerate(x,1):
        z=m+1-2*i-2*d
        for j in base:
            base[j]+=Q((2*h+z)**j-z**j,2**j)
    den=m*(m+1)*(m+2)*(m+3)
    for u in range(d+1):
        p=base.copy()
        for i,drop in [(k,u),(2*k,d-u)]:
            z=2*x[i-1]+m+1-2*i-2*d
            for j in p:
                p[j]+=Q((z-2*drop)**j-z**j,2**j)
        v=(p[2]-p20)/(m*m-1)
        c3=2*p[3]/(m*(m+1)*(m+2))
        c4=6*(p[4]-p40)/den+3*(p[2]**2-p20**2)*(Q(1,den)-Q(1,(m*(m+1))**2))
        R=(c4/v**2-1/v)/24-c3**2/(12*v**3)
        if k<=8:
            y=x[:]
            y[k-1]-=u
            y[2*k-1]-=d-u
            assert cumulants(y,m)==(v,c3,c4,R)
        yield v,R


def run(k):
    n=k**3
    v,c3,c4,R=cumulants([2*n]*k+[n]*k,n)
    grid=[]
    for (mass,y),(v1,R1) in zip(steps(n,k),changes(n,k),strict=True):
        assert abs(y-float(n*(v1/v-1)))<1e-12
        V=float(n*(R1-R))
        log_ratio=-(n-1)*log1p(y/n)/2+V*(n-1)/n-float(R)
        grid.append((mass,y,V,exp(log_ratio)))
    p=fsum(a for a,*_ in grid)
    y3=fsum(a*y**3 for a,y,_,_ in grid)/p
    change=fsum(a*w for a,_,w,_ in grid)/p
    mass=fsum(a*z for a,_,_,z in grid)*sqrt(2*pi*v)
    m1=float(c4/(3*v*v)+1/(6*v)-c3**2/(2*v**3))
    e1=fsum(a*y for a,y,_,_ in grid)/p-m1
    e2=fsum(a*y*y for a,y,_,_ in grid)/p-2*m1
    vals=[e1,e2,y3,change,mass-1]
    print('%4d '%k+' '.join('%11.6f'%(k*k*value) for value in vals))
    return vals


if __name__=='__main__':
    print('n=k^3. Each column multiplied by k^2.')
    print('   k    E[Y]-m1 E[Y^2]-2m1      E[Y^3]        E[V]    Q mass-1')
    series=[run(k) for k in (4,8,16,32,64,128,256,512)]
    for seq in zip(*series):
        assert abs(seq[-1])<.001*max(map(abs,seq))

