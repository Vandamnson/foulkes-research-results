"""Finite-field tests of the moving-frame formulas in one transverse letter."""
from math import comb
from random import Random
from collections import Counter
P=1000003
rng=Random(913050)
def div(x,y):
    return x*pow(y,-1,P)%P
def choose():
    return rng.randrange(1,P)
def shifted_y(A,c):
    return {(i,r):sum(comb(i,k)*pow(c,k,P)*A[i-k,r] for k in range(i+1))%P for i,r in A}
def shifted_v(A,h,k):
    return {(i,r):sum(comb(r,t)*comb(r-t,s)*pow(h,t,P)*pow(k,s,P)*A[i+t,r-t-s]
             for t in range(r+1) for s in range(r-t+1))%P for i,r in A}
def outcome(A,a,j):
    n=a-j
    u=A[j,0]
    G=[div(A[j+s,0],comb(j+s,j)) for s in range(n+1)]
    Z={(0,0):1}
    for h in (1,2):
        for s in range(h*n+1):
            Z[h,s]=div(sum(comb((h-1)*n,s-k)*comb(n,k)*Z.get((h-1,s-k),0)*G[k]
                       for k in range(max(0,s-(h-1)*n),min(n,s)+1)),comb(h*n,s))
    def cov(i,r,B):
        h=(i+n-1)//n
        return div(sum((-1)**k*comb(i,k)*Z[h,k]*B[i-k,r] for k in range(i+1)),u**(h+1))
    z=div(G[1],u)
    alpha=cov(j-1,1,A)
    beta=(cov(j,1,A)-z*alpha)%P
    C=shifted_v(A,-alpha,-beta)
    assert cov(j-1,1,C)==cov(j,1,C)==0
    vals={('pure',i):div(sum((-1)**k*comb(i,k)*pow(z,k,P)*G[i-k] for k in range(i+1)),u)
          for i in range(2,n+1)}
    for i,r in A:
        if r:vals['mixed',i,r]=cov(i,r,C)
    for D,r,s in ((2*j,2,2),(2*j,2,3),(2*j,3,3),(2*j+2,1,1),(2*j+1,2,1)):
        vals['pair',D,r,s]=div(sum((-1)**i*comb(D,i)*C[i,r]*C[D-i,s] for i in range(D+1)),u**2)
    return vals
def unit_slice(a,j):
    A={(i,r):0 for i in range(a+1) for r in range(a+1-i)}
    A[j,0]=1
    for i,r in A:
        if i>=j and i-j+r>=2:A[i,r]=choose()
    return A
def arbitrary(a,j):
    return {(i,r):0 if r==0 and i<j else choose() for i in range(a+1) for r in range(a+1-i)}
if __name__=='__main__':
    cnt=Counter()
    for j in range(1,6):
        for a in (2*j+3,2*j+5):
            for sample in range(3):
                A=arbitrary(a,j)
                V=outcome(A,a,j)
                for C in [shifted_y(A,choose()),shifted_v(A,choose(),0),shifted_v(A,0,choose())]:
                    assert V==outcome(C,a,j)
                    cnt['shear identities']+=len(V)
                B=unit_slice(a,j)
                S=outcome(B,a,j)
                for key,v in S.items():
                    if key[0]=='pair':
                        _,D,r,s=key
                        i=D//2
                        assert v==(-1)**i*comb(D,i)*B[i,r]*B[D-i,s]%P
                        cnt['pair leading terms']+=1
            print('checked orders',a,j,flush=True)
    print(dict(cnt))
