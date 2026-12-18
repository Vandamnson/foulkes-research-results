"""Ordinary Weyl extraction through the symmetric-function involution on
transverse letters only. No complementary minors or incidence model.
"""
from collections import Counter
from functools import cache
from itertools import combinations,permutations
from math import comb
from pathlib import Path
import sys
sys.path.insert(1,str(Path(__file__).resolve().parent.parent/'common-roots'))
from cluster import G,add,mul,hw
from full import strips, clean, ordinary
from weights import K,weight

BITS=384
B=1<<BITS


def geometric(x,k,t):
    # x*(1+B^k+...+B^(k(t-1)))
    y=0
    shift=BITS*k
    while t:
        if t&1:y=x+(y<<shift)
        t//=2
        if t:
            x+=x<<shift
            shift*=2
    return y


@cache
def changes(mu):
    counts=Counter()
    for size in range(1,len(mu)+1):
        for S in combinations(range(len(mu)),size):
            for k in range(1,mu[S[-1]]+1):
                tail=list(mu)
                for i in S:tail[i]-=k
                v=tuple(sorted(filter(None,tail),reverse=True))
                counts[size,k,v]+=size*(-1)**(size*(k-1))
    return counts


@cache
def coeff(n,c,mu):
    if not mu:return sum(v<<(BITS*i) for i,v in enumerate(G(c,n)))
    if not n or sum(mu)>n*c:return 0
    total=0
    for (size,k,v),a in changes(mu).items():
        if size<=c and k<=n:
            total+=a*geometric(coeff(n-k,c,v),k,c-size+1)
    val,rem=divmod(total,sum(mu))
    assert rem==0 and val>=0
    return val


@cache
def partial(n,c,nu):
    # Schur extraction in transverse variables alone after omega.
    tau=tuple(sum(j>=i for j in nu) for i in range(1,1+max(nu,default=0)))
    result=0
    for seq in permutations(range(len(tau))):
        mu=tuple(t-i+j for i,(t,j) in enumerate(zip(tau,seq)))
        if min(mu,default=0)<0:continue
        sign=(-1)**sum(i>j for i,j in combinations(seq,2))
        result+=sign*coeff(n,c,tuple(sorted(filter(None,mu),reverse=True)))
    # All Schur multiplicities at this stage are bounded by the dimension
    # of the original symmetric power on two plus len(nu) letters.
    assert comb(comb(c+1+len(nu),c)+n-1,n)<B
    assert result>=0
    ans=[]
    for j in range(n*c-sum(nu)+1):
        result,v=divmod(result,B)
        ans.append(v)
    assert not result and ans==ans[::-1]
    return ans


def direct(n,c,nu):
    m=sum(nu)
    out=Counter()
    for tau,i in strips(nu):
        for xi,j in strips(tau):
            for index,v in enumerate(partial(n,c,xi)):
                out[index-j]+=(-1)**(i+j)*v
    ans=[0]*(n*c-m+1)
    for i in range(nu[0],(n*c-m)//2+1):
        v=out[i]-out[i-1]
        assert v>=0
        for j in range(i,n*c-m-i+1):
            ans[j]+=v
    return tuple(ans)


def run():
    for a in range(4,7):
        for n,c in [(a,a),(a+1,a),(a,a+1)]:
            for nu in [(4,)+(1,)*(a-3),(3,2)+(1,)*(a-4)]:
                assert direct(n,c,nu)==ordinary(n,c,nu)
    print('ordinary cycle oracle cross-checks',18,flush=True)
    for a,p,s,t,r in ((11,1,5,2,1),(11,1,6,1,1),(12,1,7,1,1)):
        nu=(4,)*p+(3,)*s+(2,)*t+(1,)*r
        beta=(3,)*r+(2,)*t+(1,)*s
        diag=direct(a,a,nu)
        target=direct(a+1,a,nu)
        source=direct(a,a+1,nu)
        for n,c,v in ((a,a,diag),(a+1,a,target),(a,a+1,source)):
            assert clean(v)==clean(K(n,c,4,(4,)*(n-a)+beta))
        assert min(hw(add(target,source,-1)).values(),default=0)>=0
        print("a",a,"tail",nu,"dimensions",sum(diag),sum(source),sum(target),flush=True)
        coeff.cache_clear()
        weight.cache_clear()


if __name__=='__main__':
    run()
