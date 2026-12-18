"""Numerical checks of the flag deformation. NumPy and SciPy.
No numerical integral or threshold is an input to the proofs.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm

assert __debug__


def comm(A,B):
    return A@B-B@A


def run_flow(lam,U,B,derivative=True):
    n=len(lam)
    I=np.eye(n)
    H0=np.diag((np.array(lam)-np.mean(lam))/n)
    s=n*n
    y=np.concatenate([U.astype(complex).reshape(-1),np.zeros(1),
                      np.eye(s).reshape(-1) if derivative else np.zeros(0)])
    def ad(A):
        return np.kron(A,I)-np.kron(I,A.T)
    def fun(t,Y):
        V=Y[:s].reshape((n,n))
        H=V@H0@np.linalg.inv(V)
        A=comm(B,H)/2
        rhs=[(A@V).reshape(-1),np.array([-n*np.trace(B@H)])]
        if derivative:
            # Vary the whole frame in every direction, no use of (8).
            action=ad(A)-ad(B)@ad(H)/2
            rhs.append((action@Y[s+1:].reshape(s,s)).reshape(-1))
        return np.concatenate(rhs)
    obj=solve_ivp(fun,(0.,1.),y,method='DOP853',atol=2e-14,rtol=2e-13)
    assert obj.success
    z=obj.y[:,-1]
    V=z[:s].reshape((n,n))
    jac=np.exp(z[s])
    if derivative:
        tangent=z[s+1:].reshape(s,s)
        assert abs(jac-np.linalg.det(tangent))<5e-10
    return V,jac


def factor(lam,U,g):
    n=len(lam)
    mat=np.linalg.solve(U,g@U)
    v=1
    for h,r in enumerate(lam):
        v*=np.linalg.det(mat[:h+1,:h+1])**(r-(lam[h+1] if h+1<n else 0))
    return v


def quadratic(lam,U,B):
    n=len(lam)
    H=U@np.diag((np.asarray(lam)-np.mean(lam))/n)@U.conj().T
    A=U.conj().T@B@U
    q=n*np.linalg.norm(comm(B,H))**2/4
    for h in range(1,n):
        q+=(lam[h-1]-lam[h])*np.linalg.norm(A[h:,:h])**2/2
    return q


def samples():
    rng=np.random.default_rng(1774)
    count=0
    for lam in [(9,1),(8,4,0),(12,11,4,1),(7,7,6,4,3,0)]:
        n=len(lam)
        for _ in range(8):
            def rand():
                return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            U=np.linalg.qr(rand())[0]
            B=rand()
            B=B-B.conj().T
            B-=np.trace(B)*np.eye(n)/n
            B/=np.linalg.norm(B)
            q=quadratic(lam,U,B)
            assert q>0
            def val(t):
                V,J=run_flow(lam,U,t*B)
                return J*factor(lam,V,expm(t*B))
            # Centered second difference, then Richardson extrapolation.
            def even(t):
                return (1-(val(t)+val(-t))/2)/t**2
            assert abs((4*even(.002)-even(.004))/3-q)<2e-7*(1+q)
            count+=1
    print('Tangent determinants and quadratic coefficient passed on',count,'flags')


def quadrature():
    # For n=2, the squared modulus of the first entry is uniform.
    # The right torus and the diagonal left torus preserve the integrand
    # with this diagonal choice of the two test matrices.
    pts,weights=np.polynomial.legendre.leggauss(34)
    count=0
    for lam in [(5,0),(6,4),(9,1)]:
        for z in [.06,.13]:
            B=np.diag([1j*z,-1j*z])
            for w in [0.,1.37]:
                g=expm(B)@np.diag([np.exp(1j*w),1])
                x,y=g.diagonal()
                expected=sum(x**i*y**(sum(lam)-i) for i in range(lam[1],lam[0]+1))/(lam[0]-lam[1]+1)
                total=0j
                for pt,r in zip(pts,weights):
                    c,s=np.sqrt((1+pt)/2),np.sqrt((1-pt)/2)
                    U=np.array([[c,-s],[s,c]])
                    V,J=run_flow(lam,U,B,False)
                    total+=r*J*factor(lam,V,g)/2
                assert abs(total-expected)<5e-9
                count+=1
    print('Deformed two-variable integrals matched the character in',count,'cases')


if __name__=='__main__':
    samples()
    quadrature()

