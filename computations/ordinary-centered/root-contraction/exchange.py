"""Finite part of Width-four.md, with exact integer multiplicities."""
from functools import cache
from collections import Counter
from itertools import product
from width_four import obstruction, K, weight, includes
from cluster import hw, add, mul, G


def lower(p,s,t,r):
    a=p+s+t+r+2
    N=2*(a-3)-2+p
    W=(p-1)*(a-4)
    if t:
        J=p*(s-1)+1+(t-1)*(p+t+r-1)+r*(p+t+1)
        if t==2 and r==0:
            J-=2
    else:
        J=p*(s-1)+2+(r-1)*(p+r)
    return W,J,N


def mult(W,J,N,o):
    # U_W U_J G(2,N). For every i in the first product count terms
    # of the Gaussian with highest weight 2N - 4j in [abs(i-o),i+o].
    ans=0
    for i in range(abs(W-J),W+J+1,2):
        hi=min(i+o,2*N)
        lo=abs(i-o)
        if (i+o)%2:continue
        ans+=max(0,(hi-((hi-2*N)%4)-lo)//4+1)
    return ans


@cache
def product_low(s,t,r):
    return hw(mul(G(t+s+r+1,t),G(t+3+s,r)))


def low_cubes(p,s,t,r,obs):
    a=p+s+t+r+2
    w=p-1
    D=a-3
    E=p+s-2
    if p<3:return None
    pol=product_low(s,t,r)
    for e in range(E,-1,-4):
        for h in range(0,D+1,2):
            if not s:
                R=4*(D-h)
            else:
                R=3*D-2*h+2*((D-1)%2)
            J=w*e+R
            if all(sum(m for n,m in pol.items() if abs(n-J)<=o<=n+J and (n-J-o)%2==0)>=v
                   for o,v in obs.items()):
                return J,e,h
    return None


def direct(a,beta,obs):
    x=K(a,a,4,beta)
    y=K(a+1,a,4,(4,)+beta)
    diff=add(y,mul(x,G(a,1)),-1)
    assert includes(diff,obs)
    print("direct",a,beta,"(weight, required, available)",
          [(o,v,hw(diff).get(o,0)) for o,v in hw(obs).items()])
    weight.cache_clear()


def run():
    assert __debug__
    cases=0
    for W,J,N in product(range(6),repeat=3):
        poly=hw(mul(mul(G(W,1),G(J,1)),G(2,N)))
        assert all(poly.get(o,0)==mult(W,J,N,o) for o in range(W+J+2*N+2))
        cases+=1
    print('string counts vs direct convolution',cases)
    counts=Counter()
    missed=[]
    for r,t in product(range(3),range(40)):
        for p in range(max(1,t+r-3),t+r+2):
            if not t+r:
                assert p==1
                continue
            for s in range(0,9):
                a=p+s+t+r+2
                if a<=10 and s<8:
                    counts['prior']+=1
                    continue
                beta=(3,)*r+(2,)*t+(1,)*s
                obs=obstruction(a,beta)
                if s<2:
                    assert low_cubes(p,s,t,r,hw(obs)) is not None,(p,s,t,r)
                    counts['low cubes']+=1
                else:
                    W,J,N=lower(p,s,t,r)
                    if not all(mult(W,J,N,o)>=v for o,v in hw(obs).items()):
                        assert s<8
                        missed.append((a,p,s,t,r))
                        direct(a,beta,obs)
                        counts['direct']+=1
                    else:
                        counts['exchange']+=1
                if s==8:
                    assert lower(p,s+1,t,r)==(W+p-1,J+p,N+2)
                    nxt=hw(obstruction(a+1,beta+(1,)))
                    assert nxt=={o+1:v for o,v in hw(obs).items()}
                    counts['stable starts']+=1
    print('profiles in finite test',sorted(counts.items()))
    print('direct fallbacks',sorted(missed))
    assert len(missed)==3


if __name__=='__main__':
    run()
