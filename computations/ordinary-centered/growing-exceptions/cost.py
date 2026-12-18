"""Test the price implication on actual losses, splitting off bounded coordinates."""
from collections import Counter
from itertools import product
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'odd-cap'))
from criterion import data,cheapest,dot
from verify import labels,extract,invariants,compact
assert __debug__


@cache
def price(n,w):
    return cheapest(n,w)[0]


def main():
    cnt=Counter()
    for a,b,c,lam in labels():
        mu,eta,theta,M=data(a,b,lam,c)
        if theta is None: continue
        f=a-c
        T=extract(b,f,mu,eta)
        I=invariants(b,compact(lam[1:]))
        if T==I: continue
        assert 0<=T<I
        cnt['actual losses']+=1
        for d in range(1,len(mu)+1):
            if mu[0]-(mu[d] if d<len(mu) else 0)<f+1: continue
            for l in range(len(eta)+1):
                n=b-sum(mu[d:]+eta[l:])
                if n<2: continue
                cnt['cuts']+=1
                cnt['retained deficits']+=int(l>0)
                for w in product(range(1,4),repeat=d+l):
                    slack=dot(w,mu[:d]+eta[:l])-price(n-1,w)-(f+1)*min(w[:d])
                    assert slack>=0,(a,b,c,lam,w,n)
                    cnt['price tests']+=1
                    cnt['ties']+=int(slack==0)
    for k,v in sorted(cnt.items()): print(k,v)


if __name__=='__main__':
    main()
