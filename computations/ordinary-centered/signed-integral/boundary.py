"""Compare the actual lower coefficient at a real tilt with the signed integral.
For beta empty or (1^(n-3)), all weight spaces reduce to a single 1-d space.
No upper coefficient extraction in this test.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'volume-gain'))
from columns import H,mp,powers,reciprocal
assert __debug__


def trial(n):
    r=3
    N=n-r
    A=mp.mpf(n)**mp.mpf('.75')
    q=mp.exp(-1/A)
    X=[mp.mpf(1),q,q]
    positive=powers([H([x**i for x in X],n) for i in range(1,n+1)],1)
    exterior=powers([H([x**i for x in X],n-1) for i in range(1,N+1)],-1)
    inverse=reciprocal(X,N)
    row=[]
    for k,seq in enumerate((positive,exterior)):
        m=k*N
        mu=mp.mpf(m)/n
        h=H(X,n-mu)
        # Direct via virtual exterior series.
        exact=[(-1)**(m-j)*inverse[m-j]*positive[n-j]*exterior[j] for j in range(m+1)]
        # Integral of the cycle-index polynomial after changing only p1.
        # The shift -h*sum t_i X_i^(mu-k) gives an exponential in the series.
        inverse_shift=reciprocal([x**(k-mu) for x in X],N)
        estimate=[(-h)**j*inverse_shift[j]*seq[N-j]/mp.factorial(j+r)
                  for j in range(N+1)]
        R=mp.fsum(exact)
        S=mp.fprod(X)**mu*h**r*mp.fsum(estimate)
        for terms in [exact,estimate]:
            assert max(map(abs,terms)) < abs(mp.fsum(terms))*10**(mp.dps-30)
        z=H([x*x for x in X],n-mu)/h**2
        lead=h**n*mp.fprod(X)**mu/mp.factorial(n)*mp.exp((-1)**k*N*(N-1)*z/2)
        assert S>0 and (R<0 if (n,k)==(8,1) else R>0)
        row.extend([float(mp.log10(abs(S/R-1))),float(R/lead)])
    return row


if __name__=='__main__':
    print('One macroscopic letter, two scales n^(3/4), before upper extraction.')
    print('Error = log10(abs(integral/actual - 1)). Ratio = actual / leading trace.')
    print('  n    empty error    empty ratio    column error    column ratio')
    for n in (8,12,24,48,96,192):
        with mp.workdps(100+n):
            row=trial(n)
        with mp.workdps(130+n):
            more=trial(n)
        assert max(abs(x-y) for x,y in zip(row,more))<1e-10,(n,row,more)
        print('%3d   %12.6f   %12.6f    %12.6f   %12.6f'%(n,*row))
    assert max(row[0],row[2]) < -30
