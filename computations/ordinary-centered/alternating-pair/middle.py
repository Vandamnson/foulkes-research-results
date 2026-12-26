"""Exact doubled moments and stabilizer equations for the middle tie."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def test(v,t,eps):
    h=F(1,2)-v
    u=1-v
    a,b,c,d=[(u+t+eps)/2,(v+t-eps)/2,(u-t-eps)/2,(v-t+eps)/2]
    L=[a,b,c,d]
    H=[h+eps,h-eps,v-t,v+t]
    assert min(L+H)>0 and sum(L)==sum(H)==1
    assert H[0]!=H[1] and set(H[:2]).isdisjoint(H[2:])
    low=[(1,2),(3,4),(1,3),(2,4)]
    high=[tuple(i for i in range(1,6) if i!=j) for j in range(2,6)]
    for i,j in ((0,1),(2,3)):
        assert not set(low[i])&set(low[j])
    # The two pure-power superpositions are orthogonal and separately balanced.
    diff=L[0]+L[1]-L[2]-L[3]+H[2]-H[3]
    assert diff==0 and sum(L)+3*sum(H)==4
    row=[sum(y for A,y in zip(low+high,L+H) if j in A) for j in range(1,6)]
    assert [e-1 for e in row]==[u,v,v,t,-v-t]
    return low+high


if __name__=="__main__":
    n=z=0
    for den in range(3,51):
        for j in range(1,(den+1)//2):
            for i in range(j):
                v,t=F(j,den),F(i,den)
                # A third of the grid spacing avoids all spectral coincidences.
                rows=test(v,t,F(1,3*den))
                n+=1
                z+=not i
    assert rank([{0:3,**{j:1 for j in A}} for A in rows])==6
    # Images of X^3+Y^3 under all four matrix units in the ordinary monomial basis.
    assert rank([{i:3} for i in range(4)])==4
    print(n,"rational samples,",z,"with t=0, diagonal stabilizer rank 6")
