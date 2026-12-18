"""Exact centered binary ratios and the free limit for a tail of twos."""
from fractions import Fraction
from functools import cache
from math import pi,log
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import mixed
from slice import coefficient
assert __debug__


def centered(n,d,m):
    # Compute (1-t) times the Gaussian polynomial through degree m.
    row=[1]+[0]*m
    for j in range(1,min(n,m)+1):
        for i in range(m,d+j-1,-1):
            row[i]-=row[i-d-j]
        if j!=1:
            for i in range(j,m+1):
                row[i]+=row[i-j]
    return row


def interval(x,d):
    y=[]
    s=0
    for j,t in enumerate(x):
        s+=t
        if j>d:
            s-=x[j-1-d]
        y.append(s)
    return y


def finite(a,m):
    # For target deficit 2 the virtual expression has just three terms.
    d=a-2
    b=a+1
    s=centered(a,a-1,m)
    v=centered(b-2,d,m)
    sym2=interval(interval(v,d+1),d+1)
    for j in range(m+1):
        sym2[j]+=sum(v[j-i] for i in range(0,min(j,2*d+2)+1,2))
        assert sym2[j]%2==0
        sym2[j]//=2
    h=interval(centered(b-1,d,m),d)
    z=centered(b,d,m)
    t=[sym2[0]]+[sym2[j]+z[j-1]-h[j-1] for j in range(1,m+1)]
    return s,t


def free(m):
    # Euler recurrence for partitions.
    p=[1]+[0]*m
    for i in range(1,m+1):
        j=1
        while j*(3*j-1)<=2*i:
            k=j*(3*j-1)//2
            p[i]+=(-1)**(j-1)*(p[i-k]+(p[i-k-j] if i>=k+j else 0))
            j+=1
    t=p.copy()
    for j in range(4,m+1):
        t[j]+=t[j-2]-p[j-2]+p[j-4]
    return [x-y for x,y in zip(p,[0]+p)],t


def main():
    checks=0
    for a in range(4,12):
        n=a*(a-1)
        m=min(15,n//2)
        s,t=finite(a,m)
        for k in range(m+1):
            x=(n-k,k)
            assert s[k]==mixed(a,a-1,1,x,())
            assert t[k]==mixed(a+1,a-2,1,x,(2,))
            checks+=2
    p,t=free(15)
    for j in range(16):
        assert p[j]==coefficient((j,),())
        assert t[j]==coefficient((j,),(2,))
    print('Exact mixed checks',checks,'free checks',32)
    print('a    second difference    S/freeS    T/freeT   pi^2 T/(3m S)  pi^2 freeT/(3m freeS)')
    cases=[(a,3*a) for a in (8,16,32,64,128,256,512,1024)]
    cases.extend((a,int((2*a/log(a))**2)) for a in (24,48,96,192,384))
    p,u=free(max(m for _,m in cases))
    for a,m in cases:
        s,t=finite(a,m)
        assert 0<s[m]<=p[m] and s[m]<=t[m]<=u[m]
        print('%4d %10d       %.8f %.8f    %.8f         %.8f'%(
              a,m,float(Fraction(s[m],p[m])),float(Fraction(t[m],u[m])),
              pi**2*float(Fraction(t[m],3*m*s[m])),
              pi**2*float(Fraction(u[m],3*m*p[m]))),flush=True)


if __name__=='__main__':
    main()

