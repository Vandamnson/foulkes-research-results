"""Numerical diagnostic for the real and complex Gaussian-binomial correction."""
import numpy as np
import math
assert __debug__


def check(a,h,sign):
    f=a-2
    n=a+1
    A=a/math.log(a)
    u=0.85
    t=0.34
    k=np.arange(1,100,dtype=float)
    # K=sum_{j>=1} kappa[j] z^j / j for one nonzero color coordinate.
    def kappa(logx,y):
        X=np.exp(k*logx)
        Y=np.power(y,k)
        Z=Y*X**sign
        return (Y/(1-Y)-X**(f+1)*Z/(1-Z))/(1-X)
    # For positive colors (+ sign in the degree difference), sign=-1.
    # Their exponent is bounded by f. Correct the preceding geometric sums.
    def exact(logx,y):
        if sign==1:
            return kappa(logx,y)
        X=np.exp(k*logx)
        Y=np.power(y,k)
        Z=Y/X
        return (Y*(1-Y**f)/(1-Y)-X**(f+1)*Z*(1-Z**f)/(1-Z))/(1-X)
    L=-u/A
    base=exact(L,t)
    def slope(j):
        v=np.exp(k*(n-j+1)*L)*(1-np.exp(k*f*L))/(1-np.exp(k*L))
        return L*v.sum()
    left,right=0,n/2
    for _ in range(56):
        s=(left+right)/2
        xi=slope(s)
        if np.dot(base,np.exp(k*xi))>s:
            left=s
        else:
            right=s
    assert 0<s<n/2 and abs(np.dot(base,np.exp(k*xi))-s)<1e-8
    # Angular perturbation comparable to an inverse square root of the scale.
    ell=L+1j*h/(A*math.sqrt(A))
    y=t*np.exp(-0.3j*h/math.sqrt(A))
    pars=exact(ell,y)*np.exp(k*xi)
    # Normalized tilted complex color-count coefficients.
    coeff=np.zeros(n+1,dtype=complex)
    coeff[0]=np.exp(-np.sum(pars/k))
    for j in range(1,n+1):
        r=min(j,len(k))
        coeff[j]=np.dot(pars[:r],coeff[j-r:j][::-1])/j
    assert abs(coeff.sum()-1)<1e-9
    # Evaluate all exact Gaussian ratios via the telescoping recurrence.
    i=np.arange(1,f+1)
    g0=np.sum(np.log1p(-np.exp((n+i)*ell))-np.log1p(-np.exp((n-s+i)*ell)))+s*xi
    j=np.arange(n,dtype=float)
    diff=np.log1p(-np.exp((n-j)*ell))-np.log1p(-np.exp((f+n-j)*ell))-xi
    ratios=np.exp(np.r_[g0,g0+np.cumsum(diff)])
    answer=np.dot(coeff,ratios)
    # Taylor coefficients of exp(L(s+w)-L(s)-w*xi) through degree 4.
    modes=np.exp(k*(n-s+1)*ell)*(1-np.exp(k*f*ell))/(1-np.exp(k*ell))
    logq=[0]+[-np.sum(modes*(-k*ell)**j/k)/math.factorial(j) for j in range(1,5)]
    logq[1]-=xi
    qq=[1]
    for j in range(1,5):
        qq.append(sum(i*logq[i]*qq[j-i] for i in range(1,j+1))/j)
    dist=np.arange(n+1)-s
    errors=[abs(answer-np.dot(coeff,np.polynomial.polynomial.polyval(dist,qq[:j+1])))
            for j in (0,2,4)]
    assert errors[-1]<errors[0] and max(errors)<0.2
    return s/n,xi,errors


if __name__=='__main__':
    print('a   color   angle   s/n         xi           error-0     error-2     error-4')
    for sign in (1,-1):
        for h in (0,0.7):
            for a in (64,128,256,512,1024,2048):
                s,xi,err=check(a,h,sign)
                print('%4d  %2s     %.1f   %.6f  % .6e   %.3e   %.3e   %.3e'%(
                       a,'Y' if sign==1 else 'U',h,s,xi,*err))

