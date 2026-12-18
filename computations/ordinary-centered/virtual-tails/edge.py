"""Exact univariate coefficients at X=1 and finite diagnostics for Cycles (2)."""
from math import prod,factorial,comb,exp
from fractions import Fraction as Q
assert __debug__


def dim(k):
    return (k+1)*(k+2)//2


def row(n,d,m,tau,extend):
    # [x^m](1-x)^3 (sum_{j>=0} D(d+tau*j)x^j)^n.
    # Write the series as P/(1-x)^3 and use the sparse differential equation.
    def a(k):
        return dim(d+tau*k) if k>=0 and (extend or d+tau*k>=0) else 0
    P={j:sum((-1)**i*comb(3,i)*a(j-i) for i in range(4))
       for j in range(0,d+5)}
    P={j:c for j,c in P.items() if c}
    assert set(P)<=set([0,1,2,d+3])
    p0=P[0]
    coeff=[p0**n]
    for k in range(1,m+1):
        y=0
        for j,p in P.items():
            if j>=1 and k>=j:
                y+=p*(n*j-(k-j))*coeff[k-j]
            if k>j:
                y+=p*(3*n-3-n*j+k-j-1)*coeff[k-j-1]
        assert y%(k*p0)==0
        coeff.append(y//(k*p0))
    return coeff[m]


def checkrow():
    for tau in (-1,1):
        for d in (1,3,8):
            for n in (3,5,7):
                B=[1,-3,3,-1]+[0]*20
                for _ in range(n):
                    B=[sum(B[j]*dim(d+tau*(k-j)) for j in range(k+1)
                           if d+tau*(k-j)>=0) for k in range(len(B))]
                for m in range(len(B)):
                    assert B[m]==row(n,d,m,tau,False)


def checkcolumn():
    from cycles import roots
    for n in range(4,9):
        for tau,eps in [(-1,1),(1,1),(1,-1)]:
            assert column(n,n,tau,eps)==roots(n,n,3,(1,)*(n-3),tau,eps)


def column(n,d,tau,eps):
    # e_m[Z-T] uses (1+x)^(-3) times the exterior-power series of Z.
    m=n-3
    D=dim(d)
    D1=dim(d+tau)
    def F(N,k,sign):
        return comb(N+(k-1 if sign>0 else 0),k)
    return sum((-1)**(m-k)*comb(m-k+2,2)*F(D,n-k,eps)*F(D1,k,-eps)
               for k in range(m+1))


def main():
    checkrow()
    checkcolumn()
    print('Checked row coefficients by convolution and full columns by character expansion.')
    print('One-row lower partition, identity permutation only, m=round(n^1.5), d=n')
    print('   n  tau   exact/base    prediction    exact/pred   cap rel. change')
    for n in [10,25,50,100,200,400]:
        m=round(n**1.5)
        D=dim(n)
        for tau in (-1,1):
            D1=dim(n+tau)
            t=Q(D1,D)
            V=Q(dim(n+2*tau)*D,D1**2)-1
            actual=row(n,n,m,tau,False)
            ext=row(n,n,m,tau,True)
            sig=exp(float(V*m*m/(n-3)))
            scale=D**n*comb(n-3+m-1,m)*t**m
            obs=float(actual/scale)
            print('%4d  %+2d     %9.6f     %9.6f     %9.6f    %12.3e'%
                  (n,tau,obs,sig,obs/sig,float(Q(abs(ext-actual),abs(actual)))))
            if tau>0: assert ext==actual
    print('Full column, m=n-3, d=n, all permutations')
    print('   n   ordinary    mixed even    mixed odd   (exact / prediction)')
    for n in [8,16,32,64,128,256,512]:
        D=dim(n)
        values=[]
        for tau,eps in [(-1,1),(1,1),(1,-1)]:
            D1=dim(n+tau)
            base=Q(D**3*D1**(n-3),factorial(n))
            ratio=float(column(n,n,tau,eps)/base)*exp(eps*n*n/(2*D))
            if n>=256: assert abs(ratio-1)<.1
            values.append(ratio)
        print('%4d   %9.6f    %9.6f    %9.6f'%(n,*values))


if __name__=='__main__':
    main()

