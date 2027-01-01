"""Numerical and orbit tests for the Hall bound and the propagation step."""
from collections import Counter
from math import comb, isqrt, ceil
from random import Random


def bounds(K):
    s = isqrt(K)
    b = s//25
    assert s>=512 and b>=20
    a = (3*s+1)//2
    assert a*(a+1)//2>K and K//(2*s)<=51*s//100
    assert K//(4*s)<=26*s//100 and 4*K//5+b+3<=9*K//10
    assert K-1-4*K//5-3*s-4*s*b>=17*s
    assert 14**b>5**b*(25*(b+1))**3 and (25*(b+1))**3>K*s
    left = s*s*comb((149*s+99)//100,b)
    right = 6*K*2*s*(26*s//100)**2*comb(51*s//100,b)
    assert left>right
    return left//right


def edge(K,beta,mark,rng):
    """Sample an outgoing edge, then reverse with only the incoming record.
    beta is a histogram of the positive entries. mark=0 marks a zero.
    """
    j = sum(a*b for a,b in beta.items())
    N = 9*K//10
    assert j<=4*K//5 and sum(beta.values())+1<=N
    s,b = isqrt(K),isqrt(K)//25
    data = beta.copy()
    x = mark or 0
    if x:
        assert data[x]
        data[x] -= 1
    options = [v for v in range(x+1,x+3*s+1) if not data[v]]
    assert len(options)>=s
    raised = rng.choice(options)
    data[raised] += 1
    options = [v for v in range(2*s,4*s) if not data[v]]
    assert 100*len(options)>=149*s
    extra = rng.sample(options,b)
    data.update(extra)
    T = K-1-sum(k*v for k,v in data.items())
    assert T>=17*s
    options = [p for p in range(4*s,8*s) if not data[p] and not data[T-p]]
    assert len(options)>=s
    p = rng.choice(options)
    data.update([p,T-p])
    assert sum(k*v for k,v in data.items())==K-1 and sum(data.values())<=N
    assert len({raised,p,T-p,*extra})==b+3
    for a in (raised,p,T-p,*extra):
        assert data[a]==1
        del data[a]
    old = j-sum(k*v for k,v in data.items())
    assert old==x
    if old:
        data[old] += 1
    assert data==beta


if __name__=='__main__':
    assert __debug__
    rng = Random(1703)
    ratios = [bounds(K) for s in range(512,4097) for K in (s*s,s*s+2*s)]
    print("comparisons and minimum integer ratio",len(ratios),min(ratios))
    n = 0
    for s in (512,524,525,1024,2048):
        for K in (s*s,s*s+2*s):
            j = 4*K//5
            for c in (Counter(),Counter({1:j}),Counter({j:1}),
                      Counter(range(1,s+1)),Counter({2*s:j//(2*s)}),
                      Counter(range(2*s,2*s+s//4))):
                for mark in (None,0,*([min(c),max(c)] if c else [])):
                    edge(K,c,mark,rng)
                    n += 1
    print("orbit edges",n)
    transitions = 0
    for K in (2**18+10, 2**18+26215, 300000, 500000, 1000000, 10**9):
        for D in sorted({2,3,5,10,min(K//10,K-2**18)}):
            for q in sorted({2,D-1,D,D+1,2*D-1,2*D}):
                if q<2:
                    continue
                N = K+q-D
                a = N+1
                B = a+K+1
                assert 2*B+(a-2)*q<=a*a and 3*q+5*D<=a-1
                assert N>=9*K//10 and 2*K+4<=3*(N+1)
                assert 2*(K-3*D+1)>=K+2*q+1
                for h in sorted({0,1,D-1,D-2,D-q//2,max(0,D-q//2-1)}):
                    d,x = D-h,K-h
                    if d<=1:
                        assert x+q<=a
                        continue
                    assert x>=max(2**18,10*d,2*q+6*d)
                    H = q+2*d-2
                    assert 2*H+1<=4*x//5 and x-d-H>x//4
                    assert K-3*D+H+2<=N
                    assert x+q-d==N
                    transitions += 1
    print("propagated parameter sets",transitions)
    assert 9*(320400-1)>=11*2**18
    for a in range(320400,500001):
        for q in (2,(a-1)//11,(a-1)//10,(2*(a-1))//11,a//4):
            D = min((a-1-q)//9,(a-1-3*q)//5)
            K = a+D-q-1
            assert D>=2 and K>=max(10*D,2*q+6*D)
            assert q>=2*D or K-D>=2**18
    print("corollary endpoints",5*(500001-320400))
