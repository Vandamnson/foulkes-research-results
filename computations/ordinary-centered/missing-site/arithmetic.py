"""Test the row, support and propagation estimates with exact integer arithmetic."""
from math import isqrt
from random import Random


def ceildiv(x,y):
    return (x+y-1)//y


def limits(K):
    w = isqrt(K-1)+1
    L = K.bit_length()
    assert 2**(L-1) <= K < 2**L
    assert 26*L <= w and L >= 19
    return w,L,4*w*L


def sample(K,E):
    w,L,E0 = limits(K)
    assert E0 <= E <= K-2
    r = ceildiv(2*K,E)+2
    F = 7*E//8
    f = w*L
    C = F+r-2
    assert 3 <= r and 2*r <= F and 29*r < w
    assert 4*f <= E and 7*w*L<=2*(F+1) and 2*C>=E
    assert 100*C <= 88*E and C<=min(E,K)
    assert 2*K+r <= (E+3)*(r-1)
    for e in (1,r-1,r,C-1,C):
        assert e + K//max(r,e) <= E
    assert (E+3)*(E-1)+4 > 2*K+2
    for k in {K,E+2,(K+E+2)//2,K-1}:
        if k>=max(E+2,2**18):
            assert limits(k)[2] <= E
    assert min(E-2*f+3,E+3-f,F+1-f)>=2*w*L
    assert min(E-2*w+3,E+3-w,F+1-w)>=3*w*L
    assert 100*(K-r*r-8)>99*w*w
    assert (2*r+2)*L<=w+8*L
    assert w*w*1000**2<=1003**2*2**L


if __name__=="__main__":
    assert __debug__
    rng = Random(4455)
    count = 0
    for L in range(19,82):
        for K in [2**(L-1),2**L-1]+[rng.randrange(2**(L-1),2**L) for _ in range(32)]:
            _,_,E0 = limits(K)
            for E in {E0,E0+1,K-2,(E0+K)//2,rng.randrange(E0,K-1)}:
                sample(K,E)
                count += 1
    print("row, support and propagation inputs",count)
    for s,e,b in ((2,18,2**55),(24,18,6*2**56),(64,20,2**62)):
        E = 2**e
        # Upper bounds in fifths for log2 s.
        h = {2:5,24:23,64:30}[s]
        assert s**5<=2**h
        assert 100*4*(isqrt(s*E)+1)*(5+5*e+h)<91*5*E
        assert 2**36*(s*(E-1)+1)<=b
        assert limits(s*E)[2] <= E
        print("linear slope",s,"E cutoff",E,"automatic at",b)
