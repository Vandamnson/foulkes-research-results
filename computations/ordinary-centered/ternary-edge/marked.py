"""Normalized marked factors on real sign choices. Exact rational arithmetic."""
from fractions import Fraction as F
from collections import Counter
from functools import cache
from itertools import product
from hooks import P
from full import chi, classes
assert __debug__


def reference(gamma,eta,d,x,u,z):
    # Direct normalized logarithm of (4), then exponential by total degree.
    p,h = sum(gamma),sum(eta)

    @cache
    def H(m,k):
        if m<0:
            return F(0)
        y,v = x**k,u**k
        return ((1-v**(m+1))/(1-v)-
                y**(m+1)*(1-(v/y)**(m+1))/(1-v/y))/(1-y)

    def merge(s,t):
        return tuple(sorted(s+t,reverse=True))

    @cache
    def logterms(i,j):
        out = Counter()
        for k in range(1,i+j+1):
            if i%k or j%k:
                continue
            s,t = i//k,j//k
            w = (-1)**(k-1)*z**(k-i-j)*H(d+t-s,k)/k
            for r,c in classes(s):
                for ell,y in classes(t):
                    out[tuple(k*a for a in r),tuple(k*b for b in ell)] += w/(c*y)
        if i==0:
            out[(),(j,)] -= (1+x**j+u**j)/(j*z**j)
        elif j==0:
            out[(i,),()] -= (1+x**(-i)+u**(-i))/(i*z**i)
        elif i==j:
            out[(i,),(i,)] -= 1/(i*z**(2*i))
        return out

    @cache
    def coefficient(s,t):
        if s+t==0:
            return {((),()):F(1)}
        out = Counter()
        for i in range(s+1):
            for j in range(t+1):
                if not i+j:
                    continue
                for (r,q),v in logterms(i,j).items():
                    for (a,b),w in coefficient(s-i,t-j).items():
                        out[merge(r,a),merge(q,b)] += v*w*(i+j)/(s+t)
        return out
    return sum(v*chi(gamma,i)*chi(eta,j)
               for (i,j),v in coefficient(p,h).items())


def main():
    print('scale signed-points max-relative-error max-difference-error')
    for k in (8,16,32):
        x,u,z = F(1,2),F(1,2**k),F(2**(6*k))
        d = 3*k
        count = 0
        error = error_delta = F(0)
        for gamma,eta in (((3,1),(1,)),((1,1),(2,1)),((),(3,2)),
                          ((),(1,)*6),((2,),(1,)*3),((1,1,1),())):
            for sx,su,sz in product((-1,1),repeat=3):
                X,U,Z = x*sx,u*su,z*sz
                target = reference(gamma,eta,d,X,U,Z)
                test = P(gamma,X)*P(eta,X)
                error = max(error,abs(target-test)/(P(gamma,x)*P(eta,x)))
                count += 1
                if eta and eta[0]==1:
                    source = reference(gamma,eta[1:],d+1,X,U,Z)
                    diff = test-P(gamma,X)*P(eta[1:],X)
                    scale = P(gamma,x)*(P(eta,x)-P(eta[1:],x))
                    error_delta = max(error_delta,abs(target-source-diff)/scale)
        assert error<50*u and error_delta<200*u
        print(k,count,f'{float(error):.7g}',f'{float(error_delta):.7g}')


if __name__=='__main__':
    main()
