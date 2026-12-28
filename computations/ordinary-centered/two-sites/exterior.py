"""Long strings at common-root index at least two, small exterior dimensions."""
import sys
sys.path.insert(0, "../odd-exterior")
from gaussian import G, diff

cases=entries=0
for D in range(3,44,2):
    for x in range(1,(D+1)//2):
        for i in range(2,x):
            f=diff(G(x+i,D-x-i),G(x-i,D-x+i))
            assert min(f)>=0
            P=len(f)-1
            cases+=1
            # Character [L] times f. Deficits are in steps of two.
            for L in range(D+1,P+1):
                for k in range(L,(P+L-1)//2+1):
                    assert f[k]>=f[k-L],(D,x,i,L,k)
                    entries+=1
print("differences",cases,"nontrivial multiplicity inequalities",entries)
