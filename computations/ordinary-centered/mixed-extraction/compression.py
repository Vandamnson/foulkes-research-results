"""Exact three-letter highest polynomials, without the trace calculation."""
from math import comb
from fractions import Fraction
from identity import E,A,dot,combine,swap
from itertools import permutations
assert __debug__
unit={((0,0,0),)*3:1}
u,x,w=0,1,2

def coord(i,j):
    return {tuple(tuple(int(p==i and q==j) for q in range(3)) for p in range(3)):1}

def mul(*args):
    out=unit
    for f in args:
        res={}
        for m,c in out.items():
            for n,b in f.items():
                z=tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(m,n))
                res[z]=res.get(z,0)+c*b
        out={m:c for m,c in res.items() if c}
    return out

def powers(f,N):
    out=[unit]
    for _ in range(N):
        out.append(mul(f,out[-1]))
    return out

def bracket(i,j):
    return combine((1,mul(coord(i,0),coord(j,1))),(-1,mul(coord(i,1),coord(j,0))))

def run(n):
    det=combine(*(((-1)**sum(i>j for r,i in enumerate(p) for j in p[r+1:]),
                   mul(*(coord(i,j) for i,j in enumerate(p)))) for p in permutations(range(3))))
    J=powers(det,n)
    U=powers(coord(u,0),n+1)
    X=powers(coord(x,0),n+1)
    B=powers(bracket(x,w),n)
    C=powers(bracket(u,w),n)
    for d in range(1,n+1):
        vals=[]
        for t in range(d+1):
            m=d-t
            y=mul(J[t],U[m+1],B[m])
            # Candidate for (m+1) times A^{-1} y. Verify by applying A.
            r=mul(J[t],combine(*(((-1)**(d-k)*comb(m+1,k),
                 mul(U[m+1-k],C[k],X[k],B[m-k])) for k in range(m+1))))
            assert not E(w,x,y) and not E(x,w,y)
            assert A(u,x,r)==combine((m+1,y))
            z=Fraction(dot(y,r),(m+1)*dot(y,y))
            assert z==(Fraction(2*(-1)**t,(m+1)*(m+2)) if m%2==0 else 0)
            assert swap(w,x,r)==combine(((-1)**t,r))
            vals.append(str(z))
        print('d',d,'compression at t = 0 through d',*vals,flush=True)
if __name__=='__main__':
    run(10)
