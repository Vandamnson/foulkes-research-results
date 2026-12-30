"""Exact local checks for Square.md Sections 8.3 and 8.4."""
from fractions import Fraction as F
from random import Random

def base(value):
    return value if isinstance(value,Jet) else Jet({(0,0,0):F(value)})
class Jet:
    def __init__(self,t): self.t={i:F(v) for i,v in t.items() if v}
    def __add__(self,other):
        t=self.t.copy()
        for i,v in base(other).t.items(): t[i]=t.get(i,0)+v
        return Jet(t)
    __radd__=__add__
    def __neg__(self): return Jet({i:-v for i,v in self.t.items()})
    def __sub__(self,other): return self+-base(other)
    def __rsub__(self,other): return base(other)+-self
    def __mul__(self,other):
        t={}
        for (a,b,c),v in self.t.items():
            for (x,y,z),w in base(other).t.items():
                if a+x>1 or b+y>1 or c+z>2: continue
                key=(a+x,b+y,c+z)
                t[key]=t.get(key,0)+v*w
        return Jet(t)
    __rmul__=__mul__
    def __getitem__(self,i): return self.t.get(i,0)
    def __repr__(self): return str(self.t)
eps=Jet({(1,0,0):1})
tau=Jet({(0,1,0):1})
delta=Jet({(0,0,1):1})
def dot(x,y): return sum((a*b for a,b in zip(x,y)),base(0))
def mv(A,y): return [dot(row,y) for row in A]
def bil(A,x,y): return dot(x,mv(A,y))
def inverse(A):
    n=len(A)
    M=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        k=next((i for i in range(j,n) if M[i][j]),None)
        if k is None: return None
        M[k],M[j]=M[j],M[k]
        M[j]=[x/M[j][j] for x in M[j]]
        for i in range(n):
            if i!=j:
                M[i]=[x-M[i][j]*y for x,y in zip(M[i],M[j])]
    return [row[n:] for row in M]
def random_data(d,rng):
    def mat():
        clean=[[rng.randrange(-3,4) for j in range(d+1)] for i in range(d+1)]
        clean[0][0]=0
        pert=[[rng.randrange(-3,4) for j in range(d+1)] for i in range(d+1)]
        return [[base(clean[i][j]+clean[j][i])+delta*(pert[i][j]+pert[j][i]) for j in range(d+1)] for i in range(d+1)]
    while True:
        U=[mat() for _ in range(d)]
        B=[[T[0][i+1][0,0,0] for i in range(d)] for T in U]
        if inverse(B) is not None: break
    q=[rng.choice([1,2,3])]+[rng.randrange(-3,4) for _ in range(d)]
    return U,B,q,mat(),mat(),mat()

def solve(d,U,B,q,R,hit,quad=False):
    # Set ell(z)=eta(w)=1. Unknowns ell|_U, eta|_{z,L}.
    l=[base(0)]*(d+1)
    t=base(0)
    A=[base(1)]+[base(0)]*d
    Bi=inverse(B)
    qrecip=F(1,q[0])
    for r in range(5):
        f=dot(l,q)+tau*bil(R,l,l)+(eps if quad else 0)
        g=t*dot(A,q)+tau*bil(R,A,A)+(eps*t*t if quad else 0)
        L=[]; H=[]
        for i,T in enumerate(U):
            cross=bil(T,l,A)
            full=(3*eps if i==hit and not quad else base(0))
            L.append(2*cross+t*bil(T,l,l)+full*t)
            H.append(2*t*cross+bil(T,A,A)+full*t*t)
        if r==4:
            assert all(not z.t for z in [f,g]+L+H)
            break
        Dl=[e*F(1,2) for e in mv(Bi,L)]
        Dh=[e*F(1,2) for e in mv(Bi,H)]
        l[0]=l[0]-(f-dot(q[1:],Dl))*qrecip
        t=t-g*qrecip
        for j in range(d):
            l[j+1]=l[j+1]-Dl[j]
            A[j+1]=A[j+1]-Dh[j]
    # Basis normalized so that z,w are coordinate vectors
    inv=1+l[0]*t
    v=[(a-l[0]*b)*inv for a,b in zip(l,A)]
    w=[(b-t*a)*inv for a,b in zip(l,A)]
    return v,w
def verify(d,samples=5):
    rng=Random(125+d)
    counts=[0,0,0]
    for sample in range(samples):
        U,B,q,X,Y,R=random_data(d,rng)
        Bi=inverse(B)
        def a(T):
            return [sum(T[0][j+1][0,0,0]*Bi[j][i] for j in range(d)) for i in range(d)]
        def g(T):
            return T[0][0][0,0,1]-sum(ai*o[0][0][0,0,1] for ai,o in zip(a(T),U))
        vq,wq=solve(d,U,B,q,R,None,True)
        assert all(not any(value for (e,t,c),value in vi.t.items() if t==0) for vi in vq)
        for hit in range(d):
            v,w=solve(d,U,B,q,R,hit)
            for T in [X,Y,R]:
                assert bil(T,w,w)[0,0,1]==g(T)
                assert 2*bil(T,v,w)[1,1,1]==3*g(R)*a(T)[hit]/q[0]
            src1=-2*(2*bil(X,v,w))
            src2=-4*(2*bil(X,v,w)*bil(Y,w,w)+2*bil(Y,v,w)*bil(X,w,w))
            raw1=src1[1,1,1]/6
            raw2=src2[1,1,2]/6
            assert raw1 == -a(X)[hit]*g(R)/q[0]
            assert raw2 == -2*(a(X)[hit]*g(Y)+a(Y)[hit]*g(X))*g(R)/q[0]
            counts[0]+=1; counts[1]+=bool(raw1); counts[2]+=bool(raw2)
    print("d =",d,"full cubic mixed trials / nonzero one-square / nonzero two-square",*counts)

if __name__=='__main__':
    for d in [1,2,3,4,5]: verify(d)
