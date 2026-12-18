"""Small-degree comparison and checks of the three short exterior columns."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'critical-kernel'))
from small import direct,burnside,traces,partitions,weight
from direct import centered
from increments import strips

def finite():
    print('a tails pairs equal strict illegal')
    for a in range(2,6):
        seen=total=flat=skip=0
        for d in range(a+1,2*a+4):
            for m in range(a+1,d+1):
                for nu in partitions(d-m,m,a-2):
                    mu=(m,)+nu
                    if d-len(mu)>2*a-1 and d+sum(mu[:2])>4*a+3:continue
                    seen+=1
                    for b in range(a+1,m+1):
                        if a*b-d<m:
                            skip+=1
                            continue
                        lam=(a*b-d,)+mu
                        left=direct(a,b,lam)
                        right=direct(b,a,lam)
                        assert 0<=left<=right,(a,b,lam,left,right)
                        total+=1
                        flat+=left==right
            weight.cache_clear()
            burnside.cache_clear()
            traces.cache_clear()
        print(a,seen,total,flat,total-flat,skip,flush=True)

def samples():
    print('n k=0 k=1 k=2')
    for n in range(7,15):
        gaps=[]
        for k in range(3):
            mu=(n,n-1)+(1,)*k
            lam=((n-1)*n-sum(mu),)+mu
            cost=sum(centered(n-1,v) for v in strips(mu,n))
            u=centered(n,mu)-centered(n-1,mu)
            assert u>=cost
            if n<=8:
                from direct import ordinary
                assert ordinary(n,n-1,lam)-ordinary(n-1,n,lam)==u-cost
                weight.cache_clear()
            gaps.append(u-cost)
        print(n,*gaps,flush=True)

if __name__=='__main__':
    finite()
    samples()
