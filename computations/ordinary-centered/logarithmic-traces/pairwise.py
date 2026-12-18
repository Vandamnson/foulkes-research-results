"""Numerical diagnostics for the pairwise flow. Requires NumPy and SciPy."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent / 'balanced-flags'))
from flow_check import factor, np, solve_ivp

assert __debug__


def motion(lam,U,z,tangent=True):
    n = len(lam)
    s = n*n
    W = 1+(lam[0]-lam[-1])/n
    alpha = .11
    identity = np.eye(n)
    H0 = np.diag((np.array(lam)-np.mean(lam))/n)
    delta = z[:,None]*z.conj()[None,:]-1
    m = delta/(1+W**2*abs(delta)**2)
    C = m.sum(axis=0)-m.sum(axis=1)
    assert np.max(abs(C.real)) < 1.e-12
    initial = np.concatenate([U.reshape(-1).astype(complex),[0j],
                np.eye(s).reshape(-1) if tangent else []])

    def ad(a):
        return np.kron(a,identity)-np.kron(identity,a.T)

    def rhs(t,y):
        X = y[:s].reshape(n,n)
        H = X@H0@np.linalg.inv(X)
        A = alpha*m*H
        deriv = [(A@X).reshape(-1), [alpha*np.dot(C,np.diag(H))]]
        if tangent:
            R = ad(A) - alpha*m.reshape(s,1)*ad(H)
            deriv.append((R@y[s+1:].reshape(s,s)).reshape(-1))
        return np.concatenate(deriv)

    test = U@H0@U.conj().T
    energy = np.sum(abs(delta*test)**2/(1+W**2*abs(delta)**2))
    assert abs(np.vdot(delta*test, m*test)-energy)<1.e-10*(1+energy)
    assert np.linalg.norm(m*test,2) <= (2/(1+4*W*W)**.5)*np.linalg.norm(test,2)+1.e-12
    out = solve_ivp(rhs,(0.,1.),initial,method='DOP853',atol=1.e-13,rtol=1.e-12)
    assert out.success
    y = out.y[:,-1]
    jac = np.exp(y[s])
    if tangent:
        assert abs(jac-np.linalg.det(y[s+1:].reshape(s,s))) < 2.e-9
    X = y[:s].reshape(n,n)
    return jac*factor(lam,X,np.diag(z))


def main():
    rng = np.random.default_rng(17339)
    count = 0
    for lam in [(7,5,0),(8,4,2,0),(48,23,4,3,0),(175,70,18,8,6,0)]:
        n = len(lam)
        for i in range(10):
            U = np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
            angles = (rng.normal(size=n) if i%2 else
                      rng.uniform(-1,1,n)*np.geomspace(.0001,3,n))
            motion(lam,U,np.exp(1j*angles))
            count += 1
    print('Pairwise multiplier, energy and Jacobian on',count,'flags')
    count = 0
    points, weights = np.polynomial.legendre.leggauss(36)
    for lam in [(2,0),(6,3),(14,0),(32,5)]:
        for angle in [.01,.19,.95,2.3,3.1]:
            z = np.exp(1j*np.array([angle,0.]))
            expected = sum(z[0]**k for k in range(lam[1],lam[0]+1))/(lam[0]-lam[1]+1)
            total = 0j
            for pt,r in zip(points,weights):
                c,s = np.sqrt((1+pt)/2), np.sqrt((1-pt)/2)
                U = np.array([[c,-s],[s,c]])
                total += r*motion(lam,U,z,False)/2
            assert abs(total-expected) < 1.e-9
            count += 1
    print('Integrated pairwise flow in rank two on',count,'characters')


if __name__ == '__main__':
    main()

