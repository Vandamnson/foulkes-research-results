"""Direct polynomial evaluations of the recovery in Section 3, over a prime field."""
from itertools import combinations,combinations_with_replacement,permutations
from math import factorial,prod
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'scalar-channel'))
from direct import det

P=1000003
N=3

def rank(rows):
    a=[list(row) for row in rows]
    r=0
    for i in range(len(a[0])):
        u=next((j for j in range(r,len(a)) if a[j][i]%P),None)
        if u is None:continue
        a[r],a[u]=a[u],a[r]
        z=pow(a[r][i],-1,P)
        a[r]=[(x*z)%P for x in a[r]]
        for j in range(r+1,len(a)):
            if a[j][i]%P:a[j]=[(x-a[j][i]*y)%P for x,y in zip(a[j],a[r])]
        r+=1
    return r

def setup(k,H,G,tau):
    # One Y letter of degree 2. Gamma = (G). For k>1, tau=G and
    # beta=(G,G) via the determinant pairing on the first two columns.
    # At k=1 beta=(G+tau) and tau is even.
    assert (k==1 and tau%2==0) or (k>1 and tau==G and G>=(k-1)*k*(k+1))
    E=2*((H+2)//2)
    charge=(k+1)*E+2
    beta=(G+tau,) if k==1 else (G,G)+(0,)*(k-2)
    lam=tuple(x+charge for x in beta)+(2,)
    atoms=[(s,r) for s in range(H+1) for r in range(3) if s+r]
    labels=[t for t in combinations_with_replacement(atoms,N)
            if sum(s for s,r in t)==G and sum(r for s,r in t)==2]
    basis=[sorted(set(permutations(t))) for t in labels]
    assert len(basis)>1
    def couple(D,F,Y):
        # Symmetric centered distinguished vector paired with each
        # symmetric free orbit. Total scalar degree on D is tau.
        if k==1:
            props=[(pow((D[0][0]-D[1][0])%P,tau,P),[v[0] for v in F])]
        else:
            sx,sy=(sum(v[j] for v in D) for j in (0,1))
            props=[]
            for a in D:
                x,y=(k+1)*a[0]-sx,(k+1)*a[1]-sy
                props.append((1,[(x*v[1]-y*v[0])%P for v in F]))
        return [sum(scale*prod(pow(x,s,P)*pow(y,r,P) for x,y,(s,r) in zip(A,Y,w))
                    for w in orbit for scale,A in props)%P for orbit in basis]
    def evaluate(rows,one=False):
        total=[0]*len(basis)
        for indices in combinations(range(len(rows)),k+1):
            D=[rows[j] for j in indices]
            F=[v for j,v in enumerate(rows) if j not in indices]
            pivots=list(combinations(D,k))
            twist=factorial(k)*prod(pow(det([x[:k] for x in V]),E,P) for V in pivots)%P
            if twist:
                for V in pivots:
                    # With F=2 the two corrected Y factors exactly consume
                    # det(P)^F. This evaluates the cleared polynomial.
                    Y=[det(V+(v,))%P for v in F]
                    total=[(x+twist*y)%P for x,y in zip(total,couple(D,F,Y))]
            if one:break
        return total
    return lam,charge,basis,evaluate,couple

def balance(v):
    return tuple(-sum(x)%P for x in zip(*v))

def check(k,H,G,tau):
    rng=Random(761+k)
    lam,charge,basis,evaluate,couple=setup(k,H,G,tau)
    def sample():return tuple(rng.randrange(P) for _ in range(k+1))
    matrix=[]
    for _ in range(len(basis)+3):
        v=[sample() for _ in range(k+N)]
        v.append(balance(v))
        matrix.append(evaluate(v))
    r=rank(matrix)
    assert r==len(basis)
    for _ in range(4):
        rng.shuffle(v)
        assert evaluate(v)==matrix[-1]
        # Arbitrary raising shears and diagonal actions, including Y.
        A=[sample() for i in range(k+1)]
        factor=prod(pow(A[i][i],n,P) for i,n in enumerate(lam))%P
        w=[tuple(sum(A[i][j]*u[j] for j in range(i+1))%P for i in range(k+1)) for u in v]
        assert evaluate(w)==[x*factor%P for x in matrix[-1]]
        z=v[:-2]
        assert not any(evaluate(z+[balance(z),(0,)*(k+1)]))
    # Compare the designated block's leading coefficient to the proposed
    # coupling using finite differences across all integer interpolation nodes.
    B=[sample()[:k]+(0,) for _ in range(k)]
    F=[sample() for _ in range(N)]
    base=det([a[:k] for a in B])%P
    assert base
    deg=k*charge+tau
    dif=[]
    for t in range(deg+2):
        W=[tuple(t*x%P for x in a) for a in B]
        dif.append(evaluate(W+[balance(W+F)]+F,one=True))
    for _ in range(deg):
        dif=[[(y-x)%P for x,y in zip(u,v)] for u,v in zip(dif,dif[1:])]
    factor=factorial(deg)*factorial(k+1)*pow(base,charge,P)%P
    expected=[factor*x%P for x in couple(B+[balance(B)],F,[w[-1] for w in F])]
    assert dif[0]==dif[1]==expected and any(expected)
    print(k,H,G,tau,lam,len(basis),r,deg,4,flush=True)

if __name__=='__main__':
    print('prime',P)
    print('k H gamma1 tau1 mu vectors rank t-degree trials-per-identity')
    for args in [(1,3,4,4),(2,4,6,6),(3,10,24,24)]:check(*args)
