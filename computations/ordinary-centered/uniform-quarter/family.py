"""Test the union-of-rows constituent in Section 8 on small Schur products.
The test varies the exterior degree independently of the asymptotic example."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'shared-columns'))
from sources import partitions,transpose,multiplicities
assert __debug__


if __name__=='__main__':
    total=0
    for r in range(2,6):
        n=0
        for p in range(1,r):
            for g in range(1,7):
                for tau in partitions(g):
                    if tau[0]!=r-p: continue
                    theta=tuple(sorted((p+1,)+(1,)*(p-1)+transpose(tau),reverse=True))
                    c=dict(multiplicities(tau,p,r))[theta]
                    assert c==1,(theta,tau,p,c)
                    n+=1
        total+=n
        print("dimension",r,"multiplicity one",n)
    print("total checks",total)
