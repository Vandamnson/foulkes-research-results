"""Recover several lists simultaneously on a common line of core directions."""
from math import prod
from normalize import project, value, sample
from itertools import combinations_with_replacement
assert __debug__


def orders(d,h):
    v=h+d
    cells=[(2,1)]+[(s,t) for t in range(2,v+1) for s in range(min(t+1,h)+1)]
    for k in range(1,4):
        for row in combinations_with_replacement(cells,k):
            if sum(t for s,t in row)==v and sum(s for s,t in row)==h:
                yield row


def test(d,seed):
    g=sample(seed,d)
    I,omega,_,_=project(g,d)
    L=tuple(range(2,d+2))
    def ev(m):
        return prod(a**i for a,i in zip(L,m))
    scalar=sum(c*ev(m) for m,c in omega.items())
    assert scalar
    def Y(s,t):
        return 13*s+5*t+1
    def raw(m,s,t):
        if not s+t: return g(m,0,0)
        if (s,t) in ((1,0),(0,1),(1,1)): return 0
        return Y(s,t)*ev(m)
    sizes=[]
    for h in (1,2,3):
        modes=set()
        for row in orders(d,h):
            power=h+(h+d)+len(row)+1
            expected=I**power*scalar**(len(row)+1)*prod(Y(s,t) for s,t in row)
            assert value(raw,d,row,0)==expected
            assert row not in modes
            modes.add(row)
        sizes.append(len(modes))
    return sizes


if __name__=="__main__":
    for d in (2,3):
        vals=[test(d,s) for s in (23,31)]
        assert vals[0]==vals[1]
        print("d",d,"two ground evaluations, list counts for h=1,2,3",vals[0])
