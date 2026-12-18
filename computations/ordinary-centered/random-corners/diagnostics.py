"""Numerical spot checks for the corner, phase split, and a family of labels."""
from math import log,ceil,pi
import numpy as np
assert __debug__


def complex_normal(rng,shape):
    return (rng.normal(size=shape)+1j*rng.normal(size=shape))/2**.5


def polar(rng):
    total=0
    for r,R in [(2,16),(4,35),(6,65),(9,89)]:
        for _ in range(30):
            a=np.sort(rng.normal(size=R))*30
            G=complex_normal(rng,(r,R))
            P=G@G.conj().T
            eig,Q=np.linalg.eigh(P)
            H=(Q*eig**.5)@Q.conj().T
            V=np.linalg.solve(H,G)
            Y=(V*a)@V.conj().T
            assert np.linalg.norm(V@V.conj().T-np.eye(r))<1e-10
            assert np.linalg.norm(H@Y@H-(G*a)@G.conj().T)<1e-8
            assert np.linalg.eigvalsh(Y)[0]>=a[0]-1e-9
            # Density proof conditions on the full Gram matrix. Also check
            # the determinant for the joint characteristic function.
            T,S=[complex_normal(rng,(r,r)) for j in range(2)]
            T=(T+T.conj().T)*.2
            S=(S+S.conj().T)*.02
            M=T[None]+a[:,None,None]*S
            v=np.linalg.slogdet(np.eye(r)-1j*M)[1]
            w=np.linalg.slogdet(np.eye(r)+M@M)[1]
            assert np.max(abs(v-w/2))<1e-9
            total+=1
    print('Polar decompositions and paired characteristic functions:',total)


def blocks(rng):
    trials=0
    for R,p,L,q in [(20,2,9,1),(48,7,20,4),(80,10,35,5)]:
        for _ in range(35):
            V,_=np.linalg.qr(complex_normal(rng,(R,p)))
            D=V[:L].conj().T@V[:L]
            ev,U=np.linalg.eigh(np.eye(p)-D)
            W=V[L:]@(U*ev**-.5)@U.conj().T
            assert np.linalg.norm(W.conj().T@W-np.eye(p))<1e-9
            P=V@V.conj().T
            e=np.linalg.norm(P[L:L+q,:L])**2
            e2=np.trace(W[:q]@D@(np.eye(p)-D)@W[:q].conj().T)
            assert abs(e-e2)<1e-10
            g=np.exp(1j*rng.uniform(-.1,.1,size=R))
            g[L:L+q]*=-1
            M=V.conj().T@(g[:,None]*V)
            defect=np.linalg.norm((np.eye(R)-P)@(g[:,None]*P))**2
            full=np.linalg.norm((g[:,None]-g[None,:])*P)**2
            assert abs(defect-full/2)<1e-9
            assert 2*np.linalg.slogdet(M)[1]<=-defect+1e-9
            assert defect>=3.9*e
            trials+=1
    print('Haar block, commutator, and determinant checks:',trials)


def phase(rng):
    far=near=0
    for r in [120,298,501]:
        for _ in range(150):
            k=int(rng.integers(2,9))
            rad=10**rng.uniform(-4,-1)
            angle=rng.normal(size=r-k)*rad*10**rng.uniform(-2,3)
            z=np.exp(1j*np.r_[angle,rng.uniform(-pi,pi)+2*pi*np.arange(k)/k])
            t=r//100
            for x in (z.real,z.imag):
                y=np.sort(x)[t:r-t]
                if y[-1]-y[0]>=rad/10:
                    assert np.max(np.diff(y))>=rad/(10*r)
                    far+=1
                    break
            else:
                # Shortest arc containing at least ceil(.95*r) members.
                a=np.sort(np.angle(z))
                b=np.r_[a,a+2*pi]
                h=ceil(.95*r)
                assert np.min(b[h-1:r+h-1]-b[:r])<=2*rad
                near+=1
    print('Spectral splits:',far,'with a gap and',near,'with a large cluster')


def harmonic():
    print('  b         m    max i L_i/N   m^2 L_m/(N H)    w0    w1')
    for b in (1024,4096,16384,65536,262144,1048576):
        H=log(b)
        N=b*(b-1)
        a=np.arange(1,b,dtype=np.float64)
        B=np.sum(1/a)
        x=np.floor((N/B)/a)
        x[0]+=N-x.sum()
        m=ceil(H**3)
        assert m<b and x.sum()==N and (np.diff(x)<=0).all()
        p=(x*a).max()/N
        q=m*m*x[m-1]/(N*H)
        assert p<=1/B+1/b+1e-13 and q>=m/(B*H)-m*m/(N*H)-1e-13
        def width(t):
            y=np.r_[x[t:],0]
            n=len(y)
            z=y-y.mean()
            L=np.sum(z*z)
            T=np.sum((n-1-2*np.arange(n))*y)
            F=max(1,np.max(abs(z))/n)
            return (L+T)/(n*n-1)/F**2
        print('%7d %6d     %8.5f      %10.4f   %5.2f %5.2f'%
              (b,m,p,q,width(0),width(1)))


if __name__=='__main__':
    rng=np.random.default_rng(41132)
    polar(rng)
    blocks(rng)
    phase(rng)
    harmonic()

