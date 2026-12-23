"""Check moment bounds for individual core monomials and integer examples."""
from math import comb, factorial
from fractions import Fraction as Q
from itertools import product


def moments(alpha):
    # Unit direction from reflecting the first coordinate in (1,...,1).
    d = len(alpha)
    weights = [(Q(i==0)-Q(2,d))**2 for i in range(d)]
    assert sum(weights)==1
    dist = [1]
    for a,p in zip(alpha,weights):
        out = [0]*(len(dist)+a)
        for i,coeff in enumerate(dist):
            for j in range(a+1):
                out[i+j] += coeff*comb(a,j)*p**j/factorial(j)
        dist = out
    extra = sum(max(0,a-2) for a in alpha)
    m = [v*factorial(i) for i,v in enumerate(dist)]
    assert all(x<=2**(i+extra) for i,x in enumerate(m))
    assert sum(x*Q(1,5)**i for i,x in enumerate(m))<=Q(5,3)*2**extra


def endpoints(b,d,w,L):
    # bit_length gives an upper bound for log b.
    y = b.bit_length()
    assert b>=32*(w+d*L)+64*d*y+d*(d-1)
    b0 = d*L+2*w
    assert b-b0>=d*(d-1) and b0+1+L<=2*b
    assert 2*d*b+d<=b**3
    assert b>12*(w+d*L)+42*d*y


if __name__=='__main__':
    checks = 0
    for d in range(2,6):
        for exps in product(range(3),repeat=d-1):
            for j in (0,1,2,3,6,12):
                moments((j,)+exps)
                checks += 1
    print('monomials with possible overflow:', checks)
    for q in (19,31,101,999,10001,100001):
        b = (1<<q)+1
        d = q+1
        a = b-q
        s = b//160
        r = s+d//2
        v,h = 2*r,2*s
        w = v+h
        assert (b+3)*r+(b+1)*(a-r-s-1)+(b-1)*s==a*b
        assert 3*r+(a-r-s-1)==b+s
        assert v-h==d and r+3*w<=a
        endpoints(b,d,w,4)
        assert 38*d*w>b
        threshold = 32*(w+4*d)+64*d*b.bit_length()+d*(d-1)
        print('q, sufficient threshold per million of b:', q,threshold*10**6//b)
