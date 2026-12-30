"""Binary polynomials of Sections 8 and 9. Key order is s,t,A,B,C."""
from collections import Counter
from math import comb


def add(f,g,scale=1):
    d = Counter(f)
    for m,c in g.items():
        d[m] += scale*c
    return {m:c for m,c in d.items() if c}


def times(*args):
    d = {(0,0,0,0,0):1}
    for f in args:
        h = Counter()
        for a,x in d.items():
            for b,y in f.items():
                h[tuple(i+j for i,j in zip(a,b))] += x*y
        d = {m:c for m,c in h.items() if c}
    return d


def delta(k):
    return {(0,0,j,2*(k-j),j):(-1)**j*comb(k,j) for j in range(k+1)}


def test(n):
    s,t,A,B,C = [{tuple(int(i==j) for j in range(5)):1} for i in range(5)]
    # Q(u,v) = Auv - B(u+v) + C
    def Q(u,v):
        return add(add(times(A,u,v),times(B,add(u,v)),-1),C)
    l = add(s,t,-1)
    m = (n-1)//2
    p = Q(s,t)
    P1 = times(l,l,p,delta(m))
    P2 = times(p,p,p,delta(m-1))
    P = add(P2,P1,-1)
    R = times(l,Q(s,s),delta(m))
    for f,k in ((P1,n+3),(P2,n+3),(R,n+2)):
        for i,j,a,d,z in f:
            assert i+j+d+2*z==k and a+d+z==n
    assert P1[(3,0,0,n,0)]==P1[(0,3,0,n,0)]==-1
    assert P[(1,1,0,n-1,1)]==8
    for i,j in [(3,1),(1,3)]:
        assert P[(i,j,1,n-1,0)]==2
    for i,j in [(3,0),(0,3)]:
        assert not P.get((i,j,0,n,0),0)
    for i,j in [(2,1),(1,2)]:
        assert P[(i,j,0,n,0)]==-4
    assert [R[key] for key in ((1,1,0,n,0),(1,0,0,n-1,1),
                                (3,0,1,n-1,0),(2,0,0,n,0))]==[2,1,1,-2]


for n in range(3,104,2):
    test(n)
print('graph coefficients, orientations and mark totals passed at 51 odd regular counts')
