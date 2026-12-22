"""An exact primitive check by expanding only monomials of full support."""
from math import factorial,prod
assert __debug__

def tuples(m,n):
    if m==1:
        yield (n,)
    else:
        for x in range(n+1):
            for r in tuples(m-1,n-x):yield (x,)+r

def check(m,s):
    N=m+s-1
    Q={tuple(x+1 for x in a):factorial(N)//prod(factorial(x+1) for x in a)
       for a in tuples(m,s-1)}
    assert sum(Q.values())>0
    def power(z):
        return sum(c*prod(x**i for x,i in zip(z,a)) for a,c in Q.items())
    for a,c in Q.items():
        assert c*prod(a)==factorial(N)//prod(factorial(x-1) for x in a)
    z=(1,)*(m-1)+(1-m,)
    v=power(z)
    w=sum(c*a[-1]*z[-1]**(a[-1]-1) for a,c in Q.items())
    assert bool(v)==bool(s%2)
    if not v:assert w
    if s%2==0:
        # Divide by the last variable plus the sum of all previous ones.
        # Work in decreasing last exponent, keeping coefficients integral.
        for a in sorted(Q,key=lambda a:-a[-1]):
            if Q[a]==0:continue
            assert a[-1]>=2
            for i in range(m-1):
                b=list(a)
                b[-1]-=1
                b[i]+=1
                Q[tuple(b)]-=Q[a]
            Q[a]=0
        assert not any(Q.values())
    return len(Q)

if __name__=='__main__':
    for m in range(2,9):
        print('donors',m,'indices s from 1 to 12, monomials',
              sum(check(m,s) for s in range(1,13)))
