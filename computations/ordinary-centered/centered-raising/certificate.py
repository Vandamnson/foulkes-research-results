"""Exact coefficient certificate for the order-two transvectant, standard library."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


class Poly:
    """Arithmetic with the nonzero terms in Z[x,y,z]."""
    def __init__(self,p):
        self.coef = p if isinstance(p,dict) else {(0,0,0):p}

    @staticmethod
    def convert(p):
        return p if isinstance(p,Poly) else Poly(p)

    def __add__(self,b):
        out=Counter(self.coef)
        out.update(self.convert(b).coef)
        return Poly(dict(out))
    __radd__=__add__

    def __neg__(self):
        return Poly({z:-v for z,v in self.coef.items()})

    def __sub__(self,b):
        return self+(-b)

    def __rsub__(self,b):
        return b+(-self)

    def __mul__(self,b):
        out=Counter()
        for (i,j,k),v in self.coef.items():
            for (a,h,c),z in self.convert(b).coef.items():
                out[i+a,j+h,k+c]+=v*z
        return Poly(dict(out))
    __rmul__=__mul__

    def __pow__(self,e):
        assert e>=0
        out=Poly(1)
        for _ in range(e):
            out*=self
        return out


def C(n,s,m,j):
    return n*(n-1)*j*(j-1)-2*(n-1)*(m-1)*s*j+m*(m-1)*s*(s-1)


def U(n,s,k,M,r,e):
    m=n*(M+k)+r+e
    return ((k+2)*(k+3)*C(n,s,m,r)
            +(k+3)*M*n*(n-1)*(n*(2*r+n-1)-2*(m-1)*s)
            +2*n**3*(n-1)*M*(M-1))


def pairing(n,s,N,r,e):
    m=n*N+r+e
    A=Fraction(1)
    ans=0
    for l in range(N+1):
        j=r+n*l
        ans+=A*C(n,s,m,j)
        if l<N:
            A*=Fraction((m-j)*(m-j-1)*(j+s)*(j+s-1),
                        (j+n)*(j+n-1)*(m-j-s)*(m-j-s-1))
    return ans


def check():
    x=Poly({(1,0,0):1})
    y=Poly({(0,1,0):1})
    z=Poly({(0,0,1):1})
    groups=[(2*x+j,x+3,[(0,y+1),(z+1,y)]) for j in (5,6,7)]
    groups.append((5,2,[(0,y+1),(1,y+2),(z+2,y)]))
    total=0
    for label,(n,s,cases) in zip(("2x+5","2x+6","2x+7","5, s=2"),groups):
        bounds=[]
        for k,M in cases:
            coeffs=[U(n,s,k,M,r,e).coef for r,e in product(range(2),repeat=2)]
            assert all(t>=0 for f in coeffs for t in f.values())
            c=min(f[0,0,0] for f in coeffs)
            assert c>0
            bounds.append(c)
            total+=len(coeffs)
        print(label,"minimum constants",bounds)
    print("Nonnegative polynomials",total)
    for N in (1,2):
        p=[pairing(5,2,N,r,e) for r,e in product(range(2),repeat=2)]
        assert min(p)>0
        print("n=5, N =",N,"pairings",*(str(a) for a in p))
    comparisons=0
    for n in range(5,24):
        for s in sorted({n//2,(n+1)//2}):
            for N,r,e in product(range(1,17),range(2),range(2)):
                m=n*N+r+e
                for k in range(N+1):
                    raw=sum(comb(N-l,k)*C(n,s,m,r+n*l) for l in range(N-k+1))
                    assert raw*(k+2)*(k+3)==comb(N+1,k+1)*U(n,s,k,N-k,r,e)
                    comparisons+=1
    print("Raw coefficient identities",comparisons)


if __name__=="__main__":
    check()
