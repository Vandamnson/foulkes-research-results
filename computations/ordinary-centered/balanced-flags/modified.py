"""Jacobian checks for the two modified flag flows. NumPy and SciPy."""
from flow_check import comm, factor, np, expm, solve_ivp


def motion(lam,U,B,T,kind,k,derivative=True):
    n=len(lam)
    p=n-k
    projector=np.diag([1]*p+[0]*k)
    I=np.eye(n)
    H0=np.diag((np.array(lam)-np.mean(lam))/n)
    g=expm(B)@T
    inv=g.conj().T
    alpha=.12/(1+((1+(lam[0]-lam[-1])/n)*np.linalg.norm(g-I,2))**2)
    s=n*n
    y=np.concatenate([U.astype(complex).reshape(-1),np.zeros(1),
                      np.eye(s).reshape(-1) if derivative else np.zeros(0)])
    def ad(A):
        return np.kron(A,I)-np.kron(I,A.T)
    if kind=='both':
        op=alpha*(np.kron(g,inv.T)-np.eye(s))
    else:
        op=n/(2*p)*ad(B)@np.kron(projector,projector)
    def fun(t,Y):
        V=Y[:s].reshape((n,n))
        H=V@H0@np.linalg.inv(V)
        if kind=='both':
            A=alpha*(g@H@inv-H)
            logj=alpha*np.trace((np.trace(g)*inv-np.trace(inv)*g)@H)
        else:
            A=n/(2*p)*comm(B,projector@H@projector)
            logj=-n*np.trace(B@H)
        rhs=[(A@V).reshape(-1),np.array([logj])]
        if derivative:
            action=ad(A)-op@ad(H)
            rhs.append((action@Y[s+1:].reshape(s,s)).reshape(-1))
        return np.concatenate(rhs)
    res=solve_ivp(fun,(0.,1.),y,method='DOP853',atol=1e-13,rtol=1e-12)
    assert res.success
    z=res.y[:,-1]
    V=z[:s].reshape(n,n)
    J=np.exp(z[s])
    if derivative:
        tangent=z[s+1:].reshape(s,s)
        assert abs(J-np.linalg.det(tangent))<1e-8
    if kind!='both':
        assert np.linalg.norm((I-projector)@(V-U))<1e-10
    return J*factor(lam,V,g)


def check():
    rng=np.random.default_rng(5241)
    tests=0
    for lam in [(10,5,1,0),(19,5,4,3,1),(9,8,7,4,0,0)]:
        n=len(lam)
        p=n-2
        P=np.diag([1]*p+[0]*2)
        for _ in range(6):
            def rand():
                return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            U=np.linalg.qr(rand())[0]
            B=rand()
            B=P@(B-B.conj().T)@P
            B-=np.trace(B)*P/p
            B/=np.linalg.norm(B)
            T=np.eye(n,dtype=complex)
            T[-2:,-2:]=np.array([[0,1],[1j,0]])
            for kind in ['both','fixed']:
                motion(lam,U,.06*B,T,kind,2)
                tests+=1
            H=U@np.diag((np.asarray(lam)-np.mean(lam))/n)@U.conj().T
            A=U.conj().T@B@U
            q=n*n*np.linalg.norm(comm(B,P@H@P))**2/(4*p)
            for h in range(1,n):
                q+=(lam[h-1]-lam[h])*np.linalg.norm(A[h:,:h])**2/2
            def ev(t):
                def v(t):
                    return motion(lam,U,t*B,np.eye(n),'fixed',2,False)
                return (1-(v(t)+v(-t))/2)/t**2
            assert abs((4*ev(.002)-ev(.004))/3-q)<5e-7*(1+q)
    print('Modified flow Jacobians:',tests,'and fixed-coordinate quadratic terms:',tests//2)


def indimtwo():
    pts,weights=np.polynomial.legendre.leggauss(24)
    tests=0
    for lam in [(1,0),(6,4),(8,3)]:
        for z in [.04,.39,1.6,2.9]:
            B=np.diag([1j*z,-1j*z])
            T=np.eye(2)
            x,y=expm(B).diagonal()
            expected=sum(x**i*y**(sum(lam)-i) for i in range(lam[1],lam[0]+1))/(lam[0]-lam[1]+1)
            total=0j
            for pt,r in zip(pts,weights):
                c,s=np.sqrt((1+pt)/2),np.sqrt((1-pt)/2)
                U=np.array([[c,-s],[s,c]])
                total+=r*motion(lam,U,B,T,'both',0,False)/2
            assert abs(total-expected)<1e-9
            tests+=1
    print('Diameter flow integrated at small and large angles:',tests)


if __name__=='__main__':
    check()
    indimtwo()

