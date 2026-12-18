"""Direct ordinary coefficients and centered cap-loss sums on small shapes."""
from itertools import product
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'scalar-channel'))
from direct import ordinary,centered,weight,horizontal

def interlace(mu):
    return [tuple(x for x in v if x) for v in
            product(*(range(y,x+1) for x,y in zip(mu,mu[1:]+(0,))))]

def cyclic(a,b,mu):
    assert all(not x%2 for x in mu)
    h=0
    uses=Counter()
    for i,(x,y) in enumerate(zip(mu,mu[1:]+(0,)),2):
        for _ in range((x-y)//2):
            block=[j%a for j in range(h,h+i)]
            assert len(block)==len(set(block))
            uses.update(block)
            h+=i
    assert 2*h==sum(mu)+mu[0]
    assert 2*max(uses.values())<=b
    return max(uses.values())*2

def check(a,b,mu):
    lam=(a*b-sum(mu),)+mu
    assert len(lam)<=a and a*(a+1)-sum(mu)>=mu[0]>a
    S=ordinary(a,b,lam)
    T=ordinary(b,a,lam)
    D=centered(a+1,mu)-centered(a,mu)
    loss=[c for c in interlace(mu) if sum(mu)-sum(c)>a]
    Z=sum(centered(a,t) for t in loss)
    broad={u for t in range(mu[0]-a) for u in horizontal(mu[1:],t)}
    assert set(loss)<=broad
    if mu[1]<=a+1:assert set(loss)==broad
    old=sum(centered(a,t) for t in broad)
    assert S<=centered(a,mu) and T>=S and T-S>=D-Z
    use=0
    if b%2==0 and all(x%2==0 for x in mu):
        use=cyclic(a,b,mu)
        assert S>0 and Z>=centered(a,mu[1:])>0
    print(a,b,lam,S,T,T-S,D,Z,old,D-Z,use,flush=True)

if __name__=='__main__':
    print('a b lambda S T T-S D Z broader-Z D-Z max-used-degree')
    for a,b,rows in [
      (5,6,[(8,2,2),(8,8,2,2),(8,8,4,2),(8,6,4,4)]),
      (6,7,[(8,8,3,2),(9,8,2,2,2)]),
      (7,8,[(10,2,2,2,2,2),(10,10,2,2),(10,10,8,2),(12,10,8,2,2),(10,10,2,2,2,2)])]:
        for mu in rows:check(a,b,mu)
        weight.cache_clear()
