"""The finite character and its two derivatives for the row tilt."""
import numpy as np
from math import sqrt,pi,exp
from tilts import solve,tilted_character,E,exact_table,log


def finite_model(h,n,d):
    # Simultaneously propagate the polynomial, gradient and Hessian.
    W=np.array([(x,y,d-x-y) for y in range(d+1) for x in range(d-y+1)])/d
    z=W@E
    e=W@h
    power=[None]
    for i in range(1,n+1):
        u=np.exp(i*e)
        power.append((u.sum(),i*(u@z),i*i*(z.T*u)@z))
    H=[(1.,np.zeros(2),np.zeros((2,2)))]
    for j in range(1,n+1):
        a,b,c=0.,np.zeros(2),np.zeros((2,2))
        for i in range(1,j+1):
            x,y,t=power[i]
            u,v,w=H[j-i]
            a+=x*u
            b+=x*v+u*y
            c+=x*w+u*t+np.outer(y,v)+np.outer(v,y)
        H.append((a/j,b/j,c/j))
    return a/j,b/(a*n),(c/a-np.outer(b/a,b/a))/n


def finite_estimate(n,d,lam):
    shifted=np.array(lam)+[1,0,-1]
    x=shifted/(n*d)
    h,_=solve(x,28)
    W,_,_=finite_model(h,n,d)
    assert abs(W/tilted_character(n,d,h)-1)<1e-10
    for _ in range(25):
        W,mu,B=finite_model(h,n,d)
        assert np.linalg.eigvalsh(B)[0]>0
        if np.linalg.norm(mu-x@E)<1e-14: break
        h+=E@np.linalg.solve(B,x@E-mu)
    else:
        raise AssertionError('finite tilt did not converge')
    delta=np.prod([d*np.expm1((h[i]-h[j])/d)*np.exp(h[j]/d)
                    for i,j in [(0,1),(0,2),(1,2)]])
    assert delta>0
    return W*exp(-(shifted@h)/d)*sqrt(3)*delta/(2*pi*n*d**5*sqrt(np.linalg.det(B)))


def run():
    print('n=d     shape fractions        log10(exact)    exact/finite')
    for n in (6,12,18,24):
        d=n
        exact=exact_table(n,d)
        for p in [(4,4,4),(6,3,3),(6,4,2),(8,2,2)]:
            lam=tuple(n*d*t//12 for t in p)
            val=exact(lam)
            ans=finite_estimate(n,d,lam)
            assert ans>0
            print('%3d      (%d,%d,%d)/12         %11.4f       %10.6f'%
                      (n,*p,log(val,10) if val else float('-inf'),val/ans))


if __name__=='__main__':
    run()

