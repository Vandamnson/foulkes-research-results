"""Check the inequalities for a four-plane and the example of equality."""
from itertools import combinations,combinations_with_replacement as words
from math import comb
from stabilizer import matrix


def test(r):
    V=range(-r,r+1)
    a=b=c=0
    for P in words(V,4):
        p=sum(P)
        d=sum(x+y>0 for x,y in combinations(P,2))
        assert d==sum(x+y<p for x,y in combinations(P,2))
        J=sum(x!=y for x,y in combinations(P,2))
        for x,y in words(V,2):
            if x+y!=p or P==(0,)*4 and x==y==0: continue
            # One Q-pair in the missing space, including a possible self root.
            low=sum(t+z<p for t in P for z in (x,y))
            high=sum(t>z for t in P for z in (x,y))
            assert d+low+3*high>J+(x!=y),(P,x,y)
            a+=1
        if P==(0,)*4: continue
        for s in range(1,5):
            for L in combinations(range(4),s):
                R=set(range(4))-set(L)
                Q=[p-P[j] for j in L]
                root=sum(P[i]!=P[j] for T in (L,R) for i,j in combinations(T,2))
                low=sum(t+z<p for t in P for z in Q)
                high=sum(t>z for t in P for z in Q)
                if s>=2:
                    assert d+low+3*high>root,(P,L,Q)
                    b+=1
                elif d+low+3*high<=root:
                    c+=1
    print(r,a,b,c)


if __name__=="__main__":
    print("range theta-nonzero theta-zero partner-singleton-obstructions-to-crude-bound")
    for r in (1,2,4,7): test(r)
    for n in range(1,14):
        assert comb(n+1,2)==comb(n,2)+n
    # P=0123 and missing direction 4. The stabilizer moves positions 1,3.
    F=[frozenset(a) for a in [(0,4),(1,3),(0,1,2,3)]]
    x=(-1,-1,1,1,1)
    assert matrix(F,x)==1
    assert [s for d in (2,4) for s in combinations(range(5),d)
            if sum(x[i] for i in s)<0]==[(0,1)]
    print("dimension five, n = 1, transverse count = 1")
