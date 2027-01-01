"""Rank moment test by evaluating dual Jacobi-Trudi over truncated Z[z]."""
from functools import cache
from math import comb

assert __debug__


def choose(n,d):
    if d<0:return 0
    if n>=0:return comb(n,d)
    return (-1)**d*comb(d-1-n,d)


def determinant(A):
    # fraction-free elimination
    n=len(A)
    s=t=1
    for i in range(n-1):
       if not A[i][i]:
            for j in range(i+1,n):
                if A[j][i]:
                    A[i],A[j]=A[j],A[i]
                    s=-s
                    break
            else:return 0
       a=A[i][i]
       for h in range(i+1,n):
          if t!=a or A[h][i]:
             for j in range(i+1,n):
                 A[h][j],rem=divmod(A[h][j]*a-A[h][i]*A[i][j],t)
                 assert rem==0
       t=a
    return s*A[-1][-1]


def interpolated(arr):
    # return (f(1),f'(1),f''(1)) by Newton interpolation
    from fractions import Fraction
    val=arr[1]
    fir=0
    sec=0
    harmonic=0
    for i in range(1,len(arr)):
         arr=[y-x for x,y in zip(arr,arr[1:])]
         if i==1:
             fir=arr[0]
         else:
             cf=Fraction((-1)**i*arr[0],i*(i-1))
             fir+=cf
             sec+=2*cf*(1-harmonic)
             harmonic+=Fraction(1,i-1)
    assert int(fir)==fir and int(sec)==sec
    return val,int(fir),int(sec)


def sweep(nu):
    m=len(nu)
    p=sum(nu)
    q=nu[0]
    mu=[sum(k>=b for k in nu) for b in range(1,q+1)]
    @cache
    def value(n,i,z):
        # s_nu at virtual n ones and an i-cycle marked by z
        # i=0 inserts a second-order Casimir weight via differentiation
        def elt(d):
            if i:
                return choose(n,d)-(-1)**i*z*choose(n,d-i)
            return choose(n,d)+z*sum((-1)**(r-1)*r*choose(n,d-r) for r in range(1,d+1))
        b=[elt(d) for d in range(m+q)]
        return determinant([[b[k-a+c] if k+c>=a else 0 for c in range(q)]
                            for a,k in enumerate(mu)])
    @cache
    def eval_row(h):
        n=h-2
        # The determinant has degree at most q in z
        R=value(n,1,0)
        C,D,E=[interpolated([value(n,i,z-int(i==0)) for z in range(q+1)]) for i in (0,1,2)]
        return R,C[1],D[1]-D[0]+R,D[2]-D[1]+D[0]-R,E[0]-R,E[1]-E[0]+R,value(n,3,1)-R
    def ev(h,k):
        return sum((-1)**(h-i)*comb(h,i)*eval_row(i)[k] for i in range(h+1))
    out=[]
    for s in range(m+2,p+1):
        R=ev(s,0)
        assert (s-1)*(R+ev(s-2,4))%2==0
        T=(s-1)*(R+ev(s-2,4))//2-ev(s-1,2)
        M3=3*s*((s-1)*T+ev(s-1,3)-(s-1)*ev(s-2,5))+4*comb(s,3)*(ev(s-3,6)-R)-6*ev(s,1)
        assert R>0 and M3>=0,(nu,s,R,T,M3)
        out.append((s,R,T,M3))
    return out
