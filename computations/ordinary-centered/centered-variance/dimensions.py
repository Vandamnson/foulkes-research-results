"""Check the dimension gain and centering against exact tableau enumeration."""
from fractions import Fraction as Q
from itertools import combinations
from functools import cache
from math import prod,log,log1p,fsum,lgamma,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'linear-tails'))
from moments import contents,part
assert __debug__


def pad(p,n):
    assert n>=len(p)
    return p+(0,)*(n-len(p))


def kappa(p,n):
    z=pad(p,n)
    mean=Q(sum(p),n)
    return sum((x-mean)**2 for x in z)+sum(x-y for x,y in combinations(z,2))


def ratio(p,n):
    return prod(1+Q(x,n-i) for i,x in enumerate(p))


def checks():
    count=zero=over=0
    for N in range(2,7):
        for m in range(9):
            for p in part(m,m):
                if len(p)>N: continue
                c=contents(p,N)
                u=sum(c.values())
                v=sum(contents(p,N+1).values())
                assert Q(v,u)==ratio(p,N)
                mean=Q(m,N)
                var=sum(y*(x[0]-mean)**2 for x,y in c.items())/u
                # Var(K_i)=kappa/(N(N+1)) by the trace of the centered Casimir.
                k=kappa(p,N)
                assert var==k/(N*(N+1))
                z=tuple(i+19 for i in pad(p,N))
                assert kappa(z,N)==k
                assert kappa(p,N+1)==k+m+Q(m*m,N*(N+1))
                assert kappa(z,N+1)==k+sum(z)+Q(sum(z)**2,N*(N+1))
                if not var: zero+=1
                if kappa(z,N+1)>100*k: over+=1
                count+=1
    print('Exact tableaux, centered Casimir and rank increments:',count)
    print('Scalar weights:',zero,'more than 100-fold centered increase on padding:',over)


def rate(a,q,mode):
    # Piecewise constant tails. Summing the Weyl factors in each interval
    # via log factorials gives an independent comparison with the Riemann sum.
    r=4
    c=a-isqrt(a*q)
    h=(a-r)//2
    chunks=[(a-r,c)] if not mode else [(h,c+q),(a-r-h,c-q)]
    G=lambda n:lgamma(n+1)
    total=0
    for l in range(a-r,a-r+q):
        i=0
        row=0
        for length,value in chunks:
            row+=G(l-i+value)-G(l-i+value-length)-G(l-i)+G(l-i-length)
            i+=length
        if a<=4096:
            check=fsum(log1p(x/(l-i)) for i,x in enumerate(
                [v for length,v in chunks for _ in range(length)]))
            assert abs(row-check)<1e-7
        total+=row
    return total/(a*q)


if __name__=='__main__':
    checks()
    print('Normalized log dimension gain over q increments, R=4')
    print('        a     q   flat, q=1    flat, q     two levels, q')
    for a in (16,64,256,1024,4096,65536,1048576,16777216):
        q=isqrt(isqrt(a))
        vals=[rate(a,1,0),rate(a,q,0),rate(a,q,1)]
        print('%9d   %3d   %10.7f   %10.7f   %12.7f'%(a,q,*vals))
    print('log(4) = %.7f'%log(4))
    assert max(abs(v-log(4)) for v in vals)<.002
