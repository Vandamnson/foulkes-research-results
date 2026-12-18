"""Numerical moment diagnostics with one growing positive and one growing deficit."""
import numpy as np
from math import comb,exp,expm1,log,sqrt,pi
from scipy.optimize import root
from scipy.special import expit
assert __debug__


def solve(m,large):
    a=comb(m+2,2)
    mu=comb(m+2,3)+a
    p=max(2,int(log(m))) if not large else round(m**1.25)
    c=2*int(m**0.65/2)+1
    # Full target count. Exponents are (mu,mu,p) in the positive alphabet
    # and (c) in the negative alphabet. The mixed formula is at base c.
    f=a-c
    goal=np.array([a+1,2*mu,p,c],dtype=float)
    assert a*(a+1)-a*c-2*mu-p>=mu>=p
    w=pi/sqrt(6*(m+p+c))
    G=expm1(-w)**(-2)
    z=np.array([m*w,w,m*w+log(G/p),m*w+log(G/c)])
    K=int(m+60/w)
    H=12
    for attempt in range(5):
        i,j=np.tril_indices(H+1)
        i=i-j
        k=np.arange(K+1,dtype=float)
        mask=(k[None,:]+(i-j)[:,None]<=f)
        def stats(par):
            t,r,x,y=par
            arg=(t-x*i-y*j)[:,None]-r*k[None,:]
            prob=expit(arg)
            V=prob*(k+1)*mask
            W=V*expit(-arg)
            A=np.array([np.ones_like(i),i,j],dtype=float)
            B=V.sum(axis=1)
            e=A@B
            mean=np.array([e[0],np.sum(V*k),e[1],e[2]])
            M=np.zeros((4,4))
            idx=[0,2,3]
            M[np.ix_(idx,idx)]=(A*W.sum(axis=1))@A.T
            M[idx,1]=M[1,idx]=A@np.sum(W*k,axis=1)
            M[1,1]=np.sum(W*(k*k))
            return mean,M
        def fn(par):
            mean,M=stats(par)
            return (mean-goal)/goal,(M*np.array([1,-1,-1,-1]))/goal[:,None]
        sol=root(fn,z,jac=True,tol=1e-11)
        z=sol.x
        assert min(z[1:])>0 and np.max(np.abs(fn(z)[0]))<1e-7
        t,r,x,y=z
        # Bound the omitted zeroth, first and second raw moments by
        # the infinite orthant, including two main coordinates. For
        # degree n use (1+n)^2 exp(-minprice*n/4) <= (1+8/minprice)^2.
        minimum=min(r,x,y)
        log_bound=(t+2*log(1+8/minimum)
                   -sum(log(-expm1(-v/4)) for v in (r,r,x,y)))
        if log_bound-min(r*(K+1),min(x,y)*(H+1))/2<-20: break
        K=max(K,int(2*(log_bound+23)/r)+1)
        H=max(H,int(2*(log_bound+23)/min(x,y))+1)
    else:
        raise ArithmeticError('insufficient tail bound')
    mean,M=stats(z)
    R=mu/a
    L=max(1,abs(t),R*r)
    N=a/L
    def scale(v):
        D=1+max(0,t-v)
        return (1+D*R/L)**2/D*exp(min(0,t-v))
    n1,n2=scale(x),scale(y)
    # Split the two main columns of the covariance. Given the sum k,
    # the first coordinate is uniform on {0,...,k}.
    F=np.zeros((5,5))
    ind=[0,1,3,4]
    F[np.ix_(ind,ind)]=M
    F[:,2]=F[:,1]/2
    F[2,:]=F[1,:]/2
    F[2,2]=(M[1,1]+2*M[0,1])/12+M[1,1]/4
    U=np.array([[-t,r,0,x,y],[1,0,0,0,0],[0,0,1/R,0,0],
                [0,0,0,1,0],[0,0,0,0,1]],dtype=float)
    U=U/np.sqrt([N,N,N,n1,n2])[:,None]
    vals=np.linalg.eigvalsh(U@F@U.T)
    assert vals[0]>0
    ratios=M[2,2]/n1,M[3,3]/n2
    assert min(ratios)>0
    inv=exp(max(x,y)-t)*expm1(-r)**2
    print('m=%d a=%d p=%d c=%d B=(%.3f,%.3f) var/Nj=(%.3f,%.3f) spectrum=[%.3f,%.3f] inverse cost=%.4f'%
          (m,a,p,c,t-x,t-y,*ratios,vals[0],vals[-1],inv))
    return t-x,t-y


if __name__=='__main__':
    for mode in (False,True):
        for m in (32,128,512):
            solve(m,mode)
