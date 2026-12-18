"""Evaluate the correction at a balanced step for lambda=((2n)^k,n^k,0...)."""
from fractions import Fraction as Q
from math import sqrt,exp,log,pi,log1p,fsum
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'balanced-flags'))
from check import info,dim,branch
assert __debug__


def cumulants(x,n):
    d=Q(sum(x),n)
    assert d.denominator==1
    d=int(d)
    # Power sums of the centered staircase, shifted on all n entries by -d.
    P20=Q(n*(n*n-1),12)
    P40=Q(n*(n*n-1)*(3*n*n-7),240)
    p2=P20+n*d*d
    p3=-3*d*P20-n*d**3
    p4=P40+6*d*d*P20+n*d**4
    for i,h in enumerate(x,1):
        z=n+1-2*i-2*d
        for k in (2,3,4):
            a=Q((2*h+z)**k-z**k,2**k)
            if k==2: p2+=a
            if k==3: p3+=a
            if k==4: p4+=a
    v=(p2-P20)/(n*n-1)
    c3=2*p3/(n*(n+1)*(n+2))
    m=n*(n+1)*(n+2)*(n+3)
    c4=6*(p4-P40)/m+3*(p2*p2-P20*P20)*(Q(1,m)-Q(1,(n*(n+1))**2))
    R=(c4/v**2-1/v)/24-c3**2/(12*v**3)
    return v,c3,c4,R


def exact():
    count=0
    for n in range(3,8):
        for k in range(1,n//3+1):
            x=(2*n,)*k+(n,)*k+(0,)*(n-2*k)
            v,c3,c4,R=cumulants(x,n)
            assert v==info(x)[3]
            vals=[(sum(x)-sum(y)-3*k,Q(dim(y),dim(x))) for y in branch(x)]
            assert c3==sum(u**3*p for u,p in vals)
            assert c4==sum(u**4*p for u,p in vals)-3*(v*Q(n-1,n))**2
            for i,(p,U) in enumerate(steps(n,k)):
                y=list(x[:-1])
                y[k-1]-=i
                y[2*k-1]-=3*k-i
                assert abs(p-dim(tuple(y))/dim(x))<1.e-11
                assert abs(U-float(n*(info(tuple(y))[3]/v-1)))<1.e-11
                count+=1
    print('Calibration by ordinary Weyl dimension and cumulants:',count,'central children')


def steps(n,k):
    # Remove a trailing zero and then change only positions k and 2k.
    x=[2*n]*k+[n]*k
    m=len(x)
    v,c3,c4,R=cumulants(x,n)
    base=fsum(log((n-i)/(n-i+h)) for i,h in enumerate(x,1))
    # In the last n-1-m zero rows, falling products telescope.
    tables={}
    for i in [k,m]:
        h=x[i-1]
        table=[0.]
        for u in range(1,3*k+1):
            table.append(table[-1]+log((h+m+1-i-u)/(h+n-i-u)))
        tables[i]=table
    for u in range(3*k+1):
        a={k:u,m:3*k-u}
        logs=[base,tables[k][u],tables[m][3*k-u]]
        delta=0
        for i,c in a.items():
            h=x[i-1]
            for j,y in enumerate(x,1):
                if j in a:
                    continue
                logs.append(log1p(-c/(h-y+j-i)))
            delta+=c*(2*(h-3*k)+n-2*i-c)
        logs.append(log1p((a[m]-a[k])/(n+k)))
        # X=0, the child mean is unchanged. Removing the zero changes
        # the linear sum by the original size, then the drops change it again.
        numerator=(n*n-1)*v-(3*k)**2-n*(3*k)-delta
        child=numerator/(n*(n-2))
        yield exp(fsum(logs)), float(n*(child/v-1))


def run(k):
    n=k**3
    x,c3,c4,R=cumulants([2*n]*k+[n]*k,n)
    grid=list(steps(n,k))
    p=fsum(q for q,y in grid)
    y1=fsum(q*y for q,y in grid)/p
    y2=fsum(q*y*y for q,y in grid)/p
    ratio=fsum(q*exp(-(n-1)*log1p(y/n)/2) for q,y in grid)*sqrt(2*pi*x)
    pred=float(c4/(3*x*x)+1/(6*x)-c3*c3/(2*x**3))
    errors=[abs(y1-pred),abs(y2-2*pred),abs((ratio-1)-float(R))]
    print('%4d  %12.6f  %12.6f  %12.6f  %.3e'%(k,k*(ratio-1),float(k*R),k*y2,max(errors)))
    return errors


if __name__=='__main__':
    exact()
    print('   k   k*(mass-1)           k*R       k*E[Y^2]  max error')
    errs=[run(k) for k in [8,16,32,64,128,256,512]]
    assert max(errs[-1])<.001*max(errs[0])

