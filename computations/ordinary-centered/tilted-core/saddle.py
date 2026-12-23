"""Numerical critical point and orbital checks at one box in each tail."""
from itertools import combinations_with_replacement
from math import prod, factorial
from functools import cache
import numpy as np
import mpmath as mp


@cache
def alpha(j,k):
    return np.array([[word.count(i) for i in range(j)]
                     for word in combinations_with_replacement(range(j),k)],dtype=float)


def potential(y,z,eps,n,delta,deriv=False):
    j = len(y)
    c = n+sum(delta)//j
    rho = (j-1)/2-np.arange(j)
    A = alpha(j,j)
    U = z*np.exp(A@y)
    value = -eps*np.log(1-eps*U).sum()+(np.array(delta)+rho-c)@y
    gradient = A.T@(U/(1-eps*U))+np.array(delta)+rho-c
    factors = []
    # sigma=theta=(1). Either two singletons, one mixed site,
    # or the correction from the relation between the two tails.
    for k,sgn in [(j-1,-1),(j+1,1)]:
        X = alpha(j,k)
        p = z*np.exp(X@y)
        q = np.exp(sgn*y)
        factors.append((p.sum()-q.sum(),X.T@p-sgn*q))
    (r,dr),(s,ds) = factors
    F = r*s+U.sum()-1
    if not np.iscomplexobj(y) and F<=0:
        raise ValueError('nonpositive tail factor')
    value += np.log(F)
    gradient += (dr*s+ds*r+A.T@U)/F
    for i in range(j):
        for k in range(i):
            t = (y[i]-y[k])/2
            if abs(t)<1.e-4:
                value += t*t/6-t**4/180
                slope = t/6-t**3/90
            else:
                value += np.log(np.sinh(t)/t)
                slope = .5*(1/np.tanh(t)-1/t)
            gradient[i] += slope
            gradient[k] -= slope
    if deriv:
        return gradient
    return value


def orbital(j):
    # Compare the two determinantal expressions including all normalizations.
    mp.mp.dps = 55
    delta = [j+1,2]+[0]*(j-2)
    rho = [mp.mpf(j-1)/2-i for i in range(j)]
    x = [mp.j*(i+1)**2/(j*j) for i in range(j)]
    b = [a+r for a,r in zip(delta,rho)]
    def vand(t):
        return prod(t[k]-t[i] for i in range(j) for k in range(i+1,j))
    h = mp.det(mp.matrix([[mp.exp(t*u) for u in b] for t in x]))
    left = prod(factorial(i) for i in range(j))*h/(vand(x)*vand(b))
    q = [mp.exp(a) for a in x]
    right = mp.det(mp.matrix([[u**(delta[i]+j-i-1) for i in range(j)] for u in q]))
    right /= mp.det(mp.matrix([[u**(j-i-1) for i in range(j)] for u in q]))
    right *= vand(rho)/vand(b)*prod(mp.sinh((x[i]-x[k])/2)/((x[i]-x[k])/2)
                                   for i in range(j) for k in range(i))
    assert abs(right-left)<mp.mpf("1e-40")


def run(j,n):
    delta = [2*j]+[0]*(j-1)
    r = len(alpha(j,j))
    eps = (-1)**(n+2)
    z = n/(r+eps*n)
    args = (z,eps,n,delta)
    def grad(y):
        return potential(y,*args,deriv=True)
    def hess(y):
        # Complex-step directional derivatives of an explicit gradient.
        return np.array([grad(y+1.e-13j*d).imag/1.e-13 for d in np.eye(j)]).T
    y = np.zeros(j)
    for step in range(18):
        try:
            g = grad(y)
        except ValueError:
            assert j==4
            print(j,n,eps,'nonpositive tail factor at Newton step',step)
            return
        if np.linalg.eigvalsh(hess(y)).min()<=0:
            assert j==4
            print(j,n,eps,'loss of convexity at Newton step',step)
            return
        if max(abs(g))<1.e-10:
            break
        y -= np.linalg.solve(hess(y),g)
    assert max(abs(grad(y)))<1.e-9
    assert all(np.diff(y)>0)
    assert np.linalg.eigvalsh(hess(y)).min()>0
    # A genuine matrix displacement that does not commute with the saddle.
    A = np.diag(y)
    X = np.fromfunction(lambda k,l: ((k+1)*(l+1))%7-3,(j,j))
    X = X+1j*np.fromfunction(lambda k,l:k-l,(j,j))
    X /= np.linalg.norm(X)
    assert np.linalg.norm(A@X-X@A)>1.e-7
    B = np.array(delta)+(j-1)/2-np.arange(j)
    def shifted(t):
        Z = A+1j*t*X
        u = np.linalg.eigvals(Z)
        return potential(u,*args)+B@(np.diag(Z)-u)
    f = potential(y,*args)
    t = 1.e-4
    assert abs(shifted(t).imag)<n*1.e-10 and shifted(t).real<f
    assert abs(shifted(t)-shifted(-t).conjugate())<1.e-10
    curvature = -(shifted(t).real-f)*2/(n*t*t)
    print(j,n,eps,f"{y[0]:.7f}",f"{y[-1]:.7f}",f"{curvature:.4f}")


if __name__=="__main__":
    for j in range(2,7):
        orbital(j)
    print("orbital determinants agree through rank 6")
    print("j n sign least tilt greatest tilt curvature/n")
    for j,n in [(4,10),(4,11),(4,12),(4,13),(4,14),(5,30),(5,31),(6,110),(6,111),(7,400),(7,401)]:
        run(j,n)
