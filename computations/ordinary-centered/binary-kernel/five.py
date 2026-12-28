"""Twist one at site count five, and ordinary checks for its exceptional gap."""
import sys
sys.path.insert(0,"../adjacent-twists")
from verify import c
from spectrum import binomials, difference, G, diff, mul
sys.path.insert(0,"../root-contraction")
import involution
from cluster import add, hw


def check():
    bad=[]
    tested=0
    for L in range(5,259,2):
        g=G(4,L+1)
        rows=list(binomials(L))
        for x in range(1,(L-1)//2):
            z=difference(rows[x+1],rows[x-1])
            if min(z)>=0:continue
            # Direct full product at the remaining indices.
            S=diff(G(x+1,L-x-1),G(x-1,L-x+1))
            h=mul(g,S)
            assert h==h[::-1]
            failures=[(e,v) for e,v in hw(h).items() if v<0]
            if failures:bad.append((L,x,failures))
            tested+=1
        G.cache_clear()
    print("short widths, direct products",tested,"losses",bad)
    assert bad==[(5,1,[(0,-1)])]
    for start in range(260,272):
        for delta in (((6,10),(0,)),((36,38),(0,2))):
            vals=[sum(c(4,p,e) for e in delta[0])-sum(c(4,p,e) for e in delta[1])
                  for p in range(start,start+48,12)]
            while len(vals)>1:
                assert vals[0]>=0
                vals=[b-a for a,b in zip(vals,vals[1:])]
            assert vals==[0]
    print("quartic inequalities, residue checks",24)
    for nu in ((4,4),(4,4,2),(4,4,4)):
        h=add(tuple(involution.direct(9,6,nu)),
              tuple(involution.direct(6,9,nu)),-1)
        assert min(hw(h).values(),default=0)>=0
        print(nu,"ordinary dimension gain at 6,9",sum(h))


if __name__=="__main__":
    check()
