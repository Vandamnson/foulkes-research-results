"""Integer tests for the post-strip root and truncation of the retained list."""
from itertools import combinations_with_replacement
from math import prod

def greedy(mu,z):
    result=[]
    for v,k in zip(mu,mu[1:]+(0,)):
        used=min(v-k,z)
        z-=used
        result.append(v-used)
    assert z==0
    return tuple(result)

def greater(x,y):
    # Is the positive rational power x[0]^(1/x[1]) bigger than y[0]^(1/y[1])?
    return x[0]**y[1]>y[0]**x[1]

def root(seq):
    r=(1,1)
    u=1
    for i,z in enumerate(seq,2):
        u*=z
        if greater((u,i),r):
            r=(u,i)
    return r

def check():
    tested=cuts=raised=0
    for a in range(2,10):
        for h in range(1,6):
            for t in combinations_with_replacement(range(1,2*a+2),h):
                mu=t[::-1]
                m=mu[0]
                if m<=a or m+sum(mu)>a*(a+1):continue
                D=m-a-1
                seq=tuple(max(y,min(x,D)) for x,y in zip(mu,mu[1:]+(0,)))
                assert greedy(mu,a+1)==seq
                l=root(seq)
                k=mu[1] if h>1 else 0
                assert not(greater(l,(m,2)) and greater(l,(k,1)))
                j=sum(greater((v,1),l) for v in seq)
                assert prod(seq[:j])**l[1]==l[0]**(j+1)
                tested+=1
                if not greater(l,(m,2)):continue
                raised+=1
                ar=(a,1) if greater(l,(a,1)) else l
                d=sum(not greater(ar,(v,1)) for v in mu)
                assert d>=2
                if d==h:continue
                for u in {mu[d],a+1}:
                    after=greedy(mu[:d],a+1-u)
                    assert all(x>=y for x,y in zip(after,seq))
                    assert not greater(ar,root(after))
                    cuts+=1
    print('Prefix/strip identities',tested,'roots above sqrt(m)',raised,
          'truncations at two count choices',cuts)

if __name__=='__main__':check()

