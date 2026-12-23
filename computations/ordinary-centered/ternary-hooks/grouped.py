"""Grouped cap reductions and direct multiplicities by subset and multiset DP."""
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ternary-edge'))
from family import table
from finite import reference
assert __debug__


def breaks(a,b,N):
    g = b-a
    R = min(g,N//3)
    h,r = divmod(g,R)
    c = b
    for i in range(R):
        d = h+(i<r)
        c -= d
        yield a+i,c,d


def verify_splits():
    count = groups = 0
    for a in range(3,80):
        for N in range(3,a+1):
            for g in (1,2,3,6,12,30,51,a):
                c0 = a+g
                n0 = a
                for n,c,d in breaks(a,c0,N):
                    assert n==n0 and c+d==c0 and d>=1 and c>=a
                    assert 3*(n+1-N)<=3*a-2*N
                    assert d<=1+5*g/N
                    n0,c0 = n+1,c
                    groups += 1
                assert c0==a and n0<=a+g
                count += 1
    print('gap splittings',count,'groups',groups)


def compare(a,b,N,M,Q):
    assert M>=Q and 2*M+Q+N<=a*a
    @cache
    def at(n,c):
        # Six terms from Delta h_j(1,x,u) via the three-variable alternant.
        E = table(c-1,b,M+1,Q,True)
        H = table(c,b-N,M+1,Q,False)
        out = 0
        for j in range(n-N+1):
            v = E[N+j]
            w = H[n-N-j]
            coeff = ((0,0,1),(-1,1,-1),(j+1,0,-1),(j+1,1,1),
                     (-1,j+2,1),(0,j+2,-1))
            for dx,du,d in coeff:
                m,q = M-dx,Q-du
                out += (-1)**j*d*sum(v[r][s]*w[m-r][q-s]
                                     for r in range(m+1) for s in range(q+1))
        assert out>=0
        if n<=10 and Q+N<=12:
            tail = (M+1,Q+1)+(1,)*(N-3)
            assert out==reference((n*c-sum(tail),)+tail,n,c)
        return out

    S,T = at(a,b),at(b,a)
    gains = changes = 0
    deltas = []
    for n,c,d in breaks(a,b,N):
        G,D = at(n+1,c)-at(n,c),at(n,c+d)-at(n,c)
        assert G>=0
        gains += G
        changes += D
        deltas.append(G-D)
    extra = T-at(n+1,a)
    assert extra>=0 and T-S==gains-changes+extra and T>=S
    print(a,b,N,M,Q,S,T,gains,changes,extra,min(deltas))
    table.cache_clear()
    return changes>0 and T>S, min(deltas)<0


def main():
    verify_splits()
    print('a b N M Q S T gains changes extra least-step')
    pairs = [(5,8,3,8,3),(7,9,4,12,5),(8,10,6,15,6),(9,12,4,17,7),
             (10,15,6,22,10),(12,17,9,30,12),(15,21,10,45,15),
             (16,25,8,54,18),(18,23,12,56,21),(20,24,15,68,30)]
    counts = list(zip(*(compare(*params) for params in pairs)))
    assert sum(counts[0])>0
    print('positive change and strict final pair',sum(counts[0]))
    print('a negative individual step',sum(counts[1]))


if __name__=='__main__':
    main()
