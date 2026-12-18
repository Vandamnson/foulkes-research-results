"""Exact checks for reduction by rectangles and the source weight estimate."""
from itertools import product
from math import comb,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'singleton-count'))
from increments import coef
assert __debug__


def reduce(a,l,suffix,gaps,J,K):
    # J is a one-based gap index. Require the chosen gap to be large.
    step=2*a*a
    assert gaps[J-1]>=K*step
    rem=tuple(g%step+(K if i==J else int(g>=step))*step
              for i,g in enumerate(gaps,1))
    def shape(v):
        return tuple(sum(v[i:])+suffix[0] for i in range(l))+suffix
    lam=shape(gaps)
    gam=shape(rem)
    copies=tuple((x-y)//step for x,y in zip(gaps,rem))
    assert min(copies)>=0
    assert sum(lam)%a==0 and sum(gam)%a==0
    n,b=sum(gam)//a,sum(lam)//a
    assert b==n+sum(2*a*j*v for j,v in enumerate(copies,1))
    assert n>=2*K*J*a
    assert all(x==y+step*sum(copies[i:]) for i,(x,y) in enumerate(zip(lam,gam)))
    assert all(x==y or y>=step for x,y in zip(lam,gam))
    assert gam[J-1]>=K*step
    assert n<=(2*K*l+2*l*(l+1)+3)*a
    return sum(copies)


def gap_tests():
    count=tied=exact=largest=0
    for a in (20,100,1009):
        step=2*a*a
        for l in (3,4,6):
            K=l+4
            suffix=(a//5,1,1)
            for J in range(2,l+1):
                for phase in product((0,1,2),repeat=l):
                    gs=[phase[i]*step+(i%2 if phase[i]==1 else 0) for i in range(l)]
                    gs[J-1]+=K*step
                    # Ensure the area is divisible by a by adjusting the first gap.
                    gs[0]-=(sum(suffix)+l*suffix[0]+sum(i*x for i,x in enumerate(gs,1)))%a
                    if gs[0]<0:gs[0]+=a
                    largest=max(largest,reduce(a,l,suffix,tuple(gs),J,K))
                    count+=1
                    tied+=int(0 in gs)
                    exact+=int(any(g and g%step==0 for g in gs))
    print('Rectangle reductions',count,'tied',tied,'positive multiple',exact,'max removed',largest)


def quartic(a):
    # Fixed four-site binary power. Enumerate orbits by bounded
    # partitions with total 2a and 2a-1, then take the Weyl difference.
    def weight(m):
        return sum(
                       min(j,m-i-j)-max(0,(m-i-j+1)//2)+1
                       for i in range(a+1) for j in range(i+1)
                       if 0<=m-i-j<=2*j)
    return weight(2*a)-weight(2*a-1)


def schur_one(lam,n):
    den=prod(v-j+sum(w>j for w in lam[i+1:])
             for i,v in enumerate(lam) for j in range(v))
    return prod(n+j-i for i,v in enumerate(lam) for j in range(v))//den


def source():
    tests=positive=0
    for a,b in ((5,6),(6,8),(7,8)):
        for m,k in ((5,3),(7,4),(8,4),(9,5),(10,6)):
            for sig in ((1,),(2,),(1,1),(2,1),(2,2)):
                if a*b-m-k-sum(sig)<m: continue
                mu=(m,k)+sig
                S=sum(coef(mu,1,b,n) for n in range(a+1))
                T=sum(coef(mu,1,a,n) for n in range(b+1))
                bound=schur_one(sig,a)*comb(a+sum(sig)-1,sum(sig))*comb(a+b,a)*comb(a+k-1,a-1)
                assert 0<=S<=T and S<=bound
                tests+=1
                positive+=int(S>0)
    print('Exact ordinary pairs and source bounds',tests,'positive sources',positive)


if __name__=='__main__':
    gap_tests()
    vals=[quartic(a) for a in range(2,121)]
    assert min(vals)>0
    print('Binary quartic invariants',len(vals),'first eight',vals[:8])
    source()

