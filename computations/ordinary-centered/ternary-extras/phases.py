"""Check the shifted characteristic function, count radius and sample family."""
from cmath import exp as phase
from math import log,exp,comb,prod,sqrt,floor
from itertools import product
from decimal import Decimal, localcontext
assert __debug__


def complete(A,k):
    h = [1]+[0]*k
    for v in A:
        for j in range(1,k+1):
            h[j] += v*h[j-1]
    return h


def phases():
    count = 0
    largest = 0
    for c,alpha,beta in ((4,0.3,0.6),(6,0.2,0.9),(9,0.11,0.7)):
        e = [(i*alpha,j*beta) for j in range(c+1)
             for i in range(c+1-j) if i+j]
        A = [exp(-a-b) for a,b in e]
        cost = sum(m*(a+b) for m,(a,b) in zip(A,e))/sum(A)
        H = complete(A,28)
        for k in (1,4,11,28):
            r = H[k-1]/H[k]
            y = r*exp(-1/k)
            assert max(A)*y<1
            assert all(r**j*H[j]<=r**k*H[k]*(1+1e-12) for j in range(29))
            var = sum(y*t/(1-y*t)**2 for t in A)
            P = H[k]*y**k*prod(1-y*t for t in A)
            assert P>=exp(-1)*.75/(2+4*sqrt(var))
            for z,m,psi,theta,phi in product((0.1,1.0,6.0),(1,5,12),
                                          (0,0.15),(-0.12,0,0.07),(-0.13,0.06)):
                ph = complete([a*phase(1j*(theta*v+phi*i)) for a,(v,i) in zip(A,e)],k)
                p = r/(r+z)
                avg = sum(comb(m,j)*ph[k-j]*(z*phase(1j*psi))**(-j)
                          for j in range(min(m,k)+1))/((1+r/z)**m*H[k])
                error = abs(avg-ph[k]/H[k])
                bound = m*(m-1)*p*p/(2*k)+m*p*(abs(psi)+max(abs(theta),abs(phi))*cost)
                assert error<=bound+1e-10
                largest = max(largest,error/bound)
                count += 1
    print('characteristic estimates',count,'largest fraction of bound',f'{largest:.6f}')


def family():
    print('power of two, height/a, fourth row, gap/height, rho, m/sqrt(N)')
    for p in (16,24,40,64,128,256,512):
        a = 2**p
        l = floor(log(a))
        # Floor the fractional powers by integer comparisons.
        def ratio_root(k):
            lo,hi = 0,a+1
            while lo+1<hi:
                mid = (lo+hi)//2
                if mid**k*l<=a**k:
                    lo = mid
                else:
                    hi = mid
            return lo
        N = ratio_root(3)
        g = ratio_root(6)
        with localcontext() as ctx:
            ctx.prec = 90
            side = Decimal(N).sqrt().sqrt()/Decimal(N).ln().sqrt()
            s = int(side)
            assert min(side-s,s+1-side)>Decimal("1e-35")
        M,Q = a*a//l,3*a
        L = N+s*s
        assert 3+s<=L<=a and M>=Q>=s
        assert 2*M+Q+L+s*s<=a*a
        print(p,f'{L/a:.6f}',s+1,f'{g/L:.6f}',f'{N**3/(M*Q):.6f}',f'{s*s/sqrt(N):.6f}')


if __name__=='__main__':
    phases()
    family()
