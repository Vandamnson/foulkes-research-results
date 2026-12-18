"""Exact small coefficients and numerical tilt diagnostics for two tied rows."""
from math import comb,exp,log,pi
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'odd-cap'))
from verify import exact
assert __debug__


def raw_grid(a,h,F):
    # Include x powers through h+1 for the Weyl factor. Coefficients are
    # bounded by the unrestricted count of subsets, below its middle index.
    cells=comb(F+2,2)
    assert 2*(a+1)<=cells
    bits=comb(cells,a+1).bit_length()
    mask=(1<<((h+2)*bits))-1
    field=(1<<bits)-1
    table=[[0]*(h+1) for _ in range(a+2)]
    table[0][0]=1
    for y in range(min(h,F)+1):
        for x in range(min(F-y,h+1)+1):
            shift=x*bits
            for n in range(a+1,0,-1):
                row,prev=table[n],table[n-1]
                for j in range(y,min(h,y+(n-1)*F)+1):
                    if prev[j-y]:
                        row[j]+=(prev[j-y]<<shift)&mask
    def at(n,x,y):
        return 0 if min(x,y)<0 else (table[n][y]>>(x*bits))&field
    def char(n,r,s):
        # [X^(r,s)] times (1-X1)(1-X2)(1-X2/X1)
        return sum((-1)**(i+j)*(at(n,r-i,s-j)-at(n,r-i+1,s-j-1))
                   for i in (0,1) for j in (0,1))
    return char


def coefficients(m,excesses):
    a=comb(m+2,2)
    L=comb(m+2,3)
    h=L+max(excesses)
    S=raw_grid(a,h,a)
    T=raw_grid(a,h,a-1)
    for s in excesses:
        r=L+s
        source=S(a,r,r)
        lead=sum(T(a,r-i,r-j) for i in range(min(a,r)+1) for j in range(min(a-i,r)+1))
        cost=T(a+1,r,r)+T(a+1,r-1,r)+T(a+1,r,r-1)
        target=lead-cost
        assert 0<source<=target
        if a<=10:
            lam=(a*(a+1)-a+1-2*r,r+1,r+1)+(1,)*(a-3)
            x,ia,y,ib=exact(a,a+1,1,lam)
            assert (x,y)==(source,target)
            assert ib>=target and ia>=source
            print('Exact check (a,s):',(a,s),'(S,Ia,T,Ib):',(x,ia,y,ib))
        yield a,r,source,target,lead,cost


def saddle(a,r):
    import numpy as np
    from scipy.special import expit
    from scipy.optimize import root
    # Degeneracy j+1 in shell j. Solve for positive tilt price w in
    # each coordinate and site log radius t. Check the moments directly.
    j=np.arange(a,dtype=float)
    def equations(z):
        t,w=z
        p=expit(t-w*j)
        return np.array([np.dot(j+1,p)-a,np.dot((j+1)*j,p)-2*r])/[a,2*r]
    sol=root(equations,[1,1/(r/a+0.5)])
    assert np.linalg.norm(equations(sol.x))<1e-8
    t,w=sol.x
    assert w>0
    p=expit(t-w*j)
    v=(j+1)*p*(1-p)
    # The count and the two exponents, before the shear.
    C=np.dot(v,j)/2
    H=np.dot(v,j*(2*j+1))/6
    U=np.dot(v,j*(j-1))/6
    M=np.array([[sum(v),C,C],[C,H,U],[C,U,H]])
    J=np.linalg.det(M)
    assert J>0 and H>U
    G=1/(1-exp(-w))**2
    F=np.dot(j+1,np.logaddexp(0,t-w*j))-a*t+2*r*w
    # The common factor K in Extraction (1). In the difference
    # direction the precision is H-U. The Jacobian cancels in det.
    logK=F-log(G)-1.5*log(2*pi)-0.5*log(J)-log(H-U)-0.25/(H-U)
    return t,w,G,logK


def main():
    for m in (2,3,4,5):
        a=comb(m+2,2)
        for a,r,S,T,lead,cost in coefficients(m,[a//2+1,a]):
            if 3*r>=a*(a-1):
                print('No positive spatial price at a=%d r=%d, exact coefficients only.'%(a,r))
                continue
            t,w,G,logK=saddle(a,r)
            print('a=%d mu=(%d,%d) digits=%d,%d t=%.4f w=%.4f S/K=%.4f T/(KG)=%.4f (T/S)/G=%.4f correction/lead=%.4g'%
                  (a,r,r,len(str(S)),len(str(T)),t,w,exp(log(S)-logK),exp(log(T)-logK)/G,T/S/G,cost/lead))


if __name__=='__main__':
    main()
