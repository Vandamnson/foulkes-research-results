"""Check the exact log-step expression before taking logarithms, and test the example."""
from math import prod,log,log1p,fsum
from fractions import Fraction as Q
from polynomial import ordered,pts,smaller,polynomial
assert __debug__


def value(x,s):
    return polynomial(x,s)/prod(s+i for i in range(len(x)))


def grid():
    cases=steps=0
    peak=0.
    for n in range(4,9):
        for d in range(1,min(5,24//n+1)):
            for x in pts(n*d,n*d,n):
                if x[-1]: continue
                for F in (Q(4),Q(11,2)):
                    m=d/F
                    assert n>=4*m
                    s=n*F
                    y0=value(x,s)
                    ratio=prod((1-1/(s+v+n-i-1))/(1-1/(s+n-i-1))
                               for i,v in enumerate(x))
                    weights=[(y,Q(ordered(y,d),ordered(x,d))) for y in smaller(x,d)]
                    assert sum(p*value(y,s)/y0 for y,p in weights)==1-(s-1)/n*(ratio-1)
                    changes=[(p,log(float(value(y,s-F)/y0))) for y,p in weights]
                    assert max(abs(c) for _,c in changes)<=6*m/n
                    drift=abs(fsum(float(p)*c for p,c in changes))
                    peak=max(peak,drift/float(m*m/(n*n)+m/(n*F)))
                    cases+=1
                    steps+=len(changes)
    print('Exact exponential drift:',cases,'row and scale choices,',steps,'steps')
    print('Largest scaled log drift in grid: %.6f'%peak)


def even_split(N,l):
    q,r=divmod(N,l)
    return [q+1]*r+[q]*(l-r)


def example(h):
    # Choose log b approximately h. Only nonzero rows have to be stored.
    b=round(2**(h/log(2)))
    N=b*(b-1)
    l=int(h**.5)
    m=h**3
    y=even_split(N//2,l)+even_split(N-N//2,m)
    assert sum(y)==N and len(y)<b and y==sorted(y,reverse=True)
    def width(t):
        x=y[t:]
        n=b-t
        d=Q(sum(x),n)
        B=max(1,(x[0]-d)/n,d/n)
        L=sum(z*z for z in x)-n*d*d
        R=sum((n-1-2*i)*z for i,z in enumerate(x))
        return float((L+R)/(n*n-1)/B**2)
    psi=lambda s:2*log1p(s)-log1p(2*s)
    val=fsum(psi(m*v/N) for v in y)/m
    assert .49<m*y[m-1]/N<.51 and val>.11
    print('%4d  %6d   %.6f  %.6f   %.6f   %.6f'%(h,m,m*y[m-1]/N,val,
                                             width(0)/l,width(l)/m))


if __name__=='__main__':
    grid()
    print('   H       m   m L_m/N     T/m     w_0/l      w_l/m')
    for h in (16,24,32,48,64):
        example(h)

