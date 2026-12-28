"""Direct comparison with the shifted Schur formula and both cutoffs."""
from functools import cache
import sys
sys.path.insert(0,"../odd-exterior")
from gaussian import G, mul, diff, test

@cache
def schur(a,b,n):
    # Jacobi-Trudi on U_n
    h=diff(mul(G(n,a),G(n,b)),mul(G(n,a+1),G(n,b-1)))
    if b:
        run=next(i for i,k in enumerate(h) if k)
        assert run==b
        h=h[b:-b]
    test(h)
    return tuple(h)

def verify(r,x,y):
    H=x+r
    W=y+r
    N=H+y
    c=diff(mul(G(W,x),G(r,y-1)),mul(G(H,y),G(r,x-1)))
    c=list(c)
    total=[0]*len(c)
    for k in range(x+1):
        shift=x*y-k*N
        g=mul(G(r-1,k),schur(y-k-1,x-k,r+k))
        i,p=divmod(len(c)-len(g)-shift,2)
        assert not p and 0<=i<=len(c)-len(g)
        for h,b in enumerate(g): total[i+h]+=b
    assert c==total
    for E in (x*y,x*H):
        if E:test(mul((1,)*E,c))

if __name__=="__main__":
    rows=0
    for r in range(1,12):
        for x in range(12):
            for d in range(1,16):
                verify(r,x,x+d)
                rows+=1
    print("translated Schur formulas",rows)
    cases=terms=0
    for v in range(2,24):
        for f in range(1,2*v+2):
            r=v+f+1
            for a in range(r+1,r+2*v+8):
                for b in range(a+1,a+v+2):
                    if (a-r)*(a-r+1)>v*a+f-v+1:continue
                    cases+=1
                    for H in range(max(a-v,r),min(a,b-v-1)+1):
                        W=a+b-v-H
                        assert W>H and a*b+f-v+1-H*W>=(H-r)*(W-r)
                        terms+=1
    print("short-gap cutoffs",cases,"correction terms",terms)
