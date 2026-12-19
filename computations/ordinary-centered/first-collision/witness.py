"""Integer polarizations of the extra derivative class and the next binary rank test."""
from random import Random
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'triple-degree'))
import ranks

def test(p,slopes,extra):
    # Sum all possible placements of the two bracket slots, without the
    # common multiplicity from the other donor letters.
    v=slopes+[extra]
    def contribution(i,j):
        return sum((slopes[i]-s)*(slopes[j]-t)
                   for h,s in enumerate(v) for k,t in enumerate(v) if h!=k)
    diag=sum(contribution(i,i) for i in range(p))
    assert diag==p*(p*sum(t*t for t in slopes)-sum(slopes)**2)
    assert diag+sum(contribution(i,j) for i in range(p) for j in range(i))==0

def binary():
    two=ranks.two
    print('n y columns source rank new-loss')
    for n in range(6,12):
        for y in [2,3]:
            p=n-1
            D=2*p
            rng=Random(210713*n+1207*(n-2)+51*y+1)
            cols=[(j,u) for j in range(n+1) for u in two.profiles(D,y-j)]
            dim=sum(two.wt(p,D,y-j) for j in range(n+1))
            basis=two.Eliminate()
            for _ in range(dim+2):
                e,pol=two.sample(rng,n,True)
                basis.add({k:e[j]*pol(u)%two.P for k,(j,u) in enumerate(cols)})
            r=len(basis.rows)
            assert dim-r==1
            print(n,y,len(cols),dim,r,dim-r,flush=True)

if __name__=='__main__':
    rng=Random(991)
    for p in range(3,21):
        for _ in range(3):test(p,[rng.randrange(-10,11) for _ in range(p)],rng.randrange(-10,11))
    print('integer test 54 polarizations')
    print('prime',ranks.two.P)
    ranks.run=binary
    with TemporaryDirectory() as d:ranks.native(d)
