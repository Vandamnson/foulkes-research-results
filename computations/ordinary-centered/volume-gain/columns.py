"""Check transpositions for one or two long coordinates and a full column below."""
from pathlib import Path
import sys
from math import comb
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'intermediate-rows'))
from contour import H,mp
assert __debug__


def powers(values,sign):
    # h_j (sign=1) or e_j (sign=-1) from the power sums.
    y=[mp.mpf(1)]
    for j in range(1,len(values)+1):
        y.append(mp.fsum(sign**(l-1)*values[l-1]*y[j-l] for l in range(1,j+1))/j)
    return y


def reciprocal(X,N):
    a=[mp.mpf(1)]+[mp.mpf(0)]*N
    for x in X:
        for j in range(1,N+1):
            a[j]+=a[j-1]/x
    return a


def direct(h,n,m):
    # Independently enumerate the powers as products of triangular multiplicities.
    A=mp.mpf(n)**(mp.mpf(2)/3 if h==1 else mp.mpf(3)/5)
    q=mp.exp(-1/A)
    def slot(k,outer):
        y=[mp.mpf(1)]+[mp.mpf(0)]*outer
        for i in range(k+1):
            mult=comb(i+3-h,3-h)*comb(k-i+h-1,h-1)
            new=[mp.mpf(0)]*(outer+1)
            for u in range(outer+1):
                v=comb(mult,u) if k==n-1 else comb(mult+u-1,u)
                for j in range(outer-u+1):
                    new[j+u]+=y[j]*v*q**(u*i)
            y=new
        return y
    a,b=slot(n,n),slot(n-1,n)
    c=reciprocal([1]*h+[q]*(4-h),m)
    return mp.fsum((-1)**(m-k)*c[m-k]*a[n-k]*b[k] for k in range(m+1))


def trial(h,n):
    d=n
    N=n-4
    A=mp.mpf(n)**(mp.mpf(2)/3 if h==1 else mp.mpf(3)/5)
    q=mp.exp(-1/A)
    X=[mp.mpf(1)]*h+[q]*(4-h)
    a=powers([H([x**i for x in X],d) for i in range(1,n+1)],1)
    b=powers([H([x**i for x in X],d-1) for i in range(1,n+1)],-1)
    c=reciprocal(X,N)
    results=[]
    for m in (0,N):
        # [e_m] s_beta(Z-T) from the virtual exterior series.
        terms=[(-1)**(m-k)*c[m-k]*a[n-k]*b[k] for k in range(m+1)]
        R=mp.fsum(terms)
        assert R>0 and max(map(abs,terms))<R*10**(mp.dps-25)
        if n<=12:
            assert abs(direct(h,n,m)/R-1)<mp.mpf('1e-45')
        mu=mp.mpf(m)/n
        D=d-mu
        logH=lambda t:mp.log(H(X,t))
        a0=-mp.diff(logH,D)
        V=mp.diff(logH,D,2)
        quad=0 if not m else N*(1-mu)**2
        omega=n*n*H([x*x for x in X],D)/(2*H(X,D)**2)
        base=H(X,D)**n/mp.factorial(n)*mp.fprod(X)**mu
        pred=base*mp.exp(a0*4*mu+V*quad/2+(omega if not m else -omega))
        results+=[float(omega),float(R/pred)]
    return results


def main():
    print('All cycles before upper extraction. Ratios are observed / predicted.')
    print('h    n   empty Omega   empty ratio    column Omega  column ratio')
    for h in (1,2):
        for n in (8,12,24,48,96,192):
            with mp.workdps(90+n//2):
                values=trial(h,n)
                print('%d  %3d     %9.6f    %10.6f     %9.6f     %9.6f'%(h,n,*values))
            if n in (12,48,192):
                with mp.workdps(120+n//2):
                    finer=trial(h,n)
                    assert max(abs(x-y) for x,y in zip(finer,values))<1e-12


if __name__=='__main__':
    main()

