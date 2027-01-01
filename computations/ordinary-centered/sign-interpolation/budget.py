"""Check the reserved scalar degree and all-gap transition inequalities."""
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'last-power'))
from one import principal, truncated, partitions

assert __debug__


def parameters(D,q,K):
    E = K-D
    N = E+q
    H = q+2*D-2
    J = 2*H+1
    W = D+H-2
    f = E-H
    assert K>=2*W+8 and 0<J<K and 1<=f<E
    assert N>=H+3 and 3*H+1<=(N-1)*H
    assert H+f-1+q==N-1
    return E,N,H,J,W,f


def budget(D,q,K):
    E,N,H,J,W,f = parameters(D,q,K)
    # Check the large-entry move separately from the older small supports.
    # Enumerate all contributing tails when W<=12, then sample high tails.
    @cache
    def series(m,shape):
        return principal((m-sum(shape),)+shape,K)

    @cache
    def value(m,shape,t,z):
        seq,contents = series(m,shape)
        if not seq:
            return 0
        p = seq[t]-seq[t-1]-truncated(seq,contents,t,t-z)
        assert p>=0
        return p

    def shapes(z):
        for c in range(z+2):
            if W<=12 or c<=6:
                yield from partitions(c,c)
            else:
                yield (c,)
                yield (1,)*c
                yield (c-1,1)
                yield (c-2,2)

    count = active = skip = 0
    for e in range(f+1,E+1):
        occupied = set()
        for eps,m,w in [(0,N+1,K-e-1),(1,N,D-2)]:
            for u in range(w//2+1):
                z = w-2*u
                t = K-u
                j0 = K-1-2*u-eps
                j = j0-int(j0<=J)
                assert 0<=j<K and j!=J and j not in occupied
                occupied.add(j)
                skip += j0!=j
                assert min(t-z,j-z)>W and N-z-1>=z+1
                for shape in shapes(z):
                    x = value(m,shape,t,z)
                    y = value(N,shape,j,z)
                    assert x==y
                    if not eps:
                        assert e+sum(shape)<=N and e+q<=N
                    count += 1
                    active += bool(x)
    print("D q K compared positive shifted",D,q,K,count,active,skip,flush=True)
    series.cache_clear()
    value.cache_clear()


def transitions():
    steps = heights = endpoints = 0
    for D in range(2,61):
        for q in sorted({2*D, 2*D+1, 5*D, 42*D-1, 42*D, 42*D+1, 100*D}):
            K0 = 2*q+6*D
            for K in (K0,K0+1,2*K0+7):
                a = K+q-D+1
                B = a+K+1
                l0 = K-3*D
                assert l0+q+2*D==a-1
                assert B+2*q<=a+2*(l0+1)
                heights += 1
                for h in range(D):
                    x,d = K-h,D-h
                    i = a+1+h
                    assert x==B-i and x+q==a+d-1
                    if d>1:
                        assert x>=2*q+6*d
                        E,N,H,J,W,f = parameters(d,q,x)
                        assert l0+H+2<=N==a-1
                        assert 2*(B-h)+(a-2)*q<=a*a
                        assert 2*B+(a-2)*q<=(i-1)*a+1
                    else:
                        assert x+q<=a
                    steps += 1
    for a in range(23,50001):
        for q in {2*((a-1)//11), (2*(a-1)+10)//11, a//4, (a-11)//3}:
            D = min(q//2,(a-1-3*q)//5)
            if D<2:
                continue
            K = a+D-q-1
            assert q>=2*D and K>=2*q+6*D
            assert 11*D<=a-1
            assert 2*D+2>q or K+1<2*q+6*(D+1)
            endpoints += 1
    print("height cutoffs, steps, corollary endpoints",heights,steps,endpoints)


if __name__=='__main__':
    for D,q in [(2,4),(2,5),(2,8),(2,10),(3,6),(3,7),(4,8),(5,10)]:
        budget(D,q,2*q+6*D)
    for D in (2,3,4):
        budget(D,2*D,10*D+3)
    transitions()
