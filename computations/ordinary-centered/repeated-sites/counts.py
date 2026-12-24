"""Check colored profiles, the scalar budget and the choice of a row cutoff."""
from functools import cache
from math import comb, log, sqrt
from random import Random
from groups import parts
assert __debug__


@cache
def colored(t,k):
    # Split total scalar cost among k types and assign one partition to each.
    if k==0:
        return int(t==0)
    return sum(sum(1 for p in parts(i))*colored(t-i,k-1) for i in range(t+1))


def profiles():
    values=0
    for k in range(1,11):
        n=29
        dp=[1]+[0]*n
        for j in range(1,n+1):
            dp=[sum(dp[i-j*q]*comb(k+q-1,q) for q in range(i//j+1)) for i in range(n+1)]
        for t,x in enumerate(dp):
            assert x==colored(t,k)
            if t:
                # The ordinary partition bound p(i) <= exp(3 sqrt(i)).
                assert log(x) <= (k-1)*log(t+1)+3*sqrt(k*t)
            values+=1
    print("colored counts",values,"last",dp[-1])


def budget():
    # Exercise the two branches supplying scalar room. These finite inputs
    # illustrate the arithmetic, without imposing the asymptotic scale on R.
    seen=positive=0
    for a in (10**23,10**27,10**31):
        for R in (17,109,251,10**5,10**7,10**10):
            B=a*a//R
            for k in (1,2,3,7,11):
                for F in (0,1,2,8,23,89):
                    T=B*F//89
                    N=int(2*max(sqrt(B)/(log(sqrt(R)))**.75,sqrt(k*T)))+1
                    U=(4*N*N+a-1)//a
                    P=N*U
                    assert 4*N**3<=a*P<4*N**3+a*N and P>=a
                    if k*T and sqrt(k*T)>=sqrt(B)/(log(sqrt(R)))**.75:
                        assert N*N<=9*k*T
                        assert a*P<=36*k*T*N+a*N
                    if P<B//10 and T<3*P:
                        X=B//4
                        S=B-X-T
                        assert B-a-S-P>=max(2,X-2*P)
                    if T>=3*P:
                        S=B-T
                        assert B-a-S-P>=2
                        positive+=1
                    seen+=1
    print("budget inputs",seen,"room from T alone",positive)
    assert positive>0
    # Negative control with R beyond the allowed log^4(a).
    a,R=10**15,10**10
    assert R>log(a)**4
    B=a*a//R
    N=int(2*sqrt(B)/(log(sqrt(R)))**.75)+1
    P=N*((4*N*N+a-1)//a)
    X=B//4
    S=B-X
    assert P<a and B-a-S-P<X-2*P
    print("outside range: a, R, P, excess over X-2P",a,R,P,P-a)


def entropy():
    # Test in log coordinates. Row lengths occur in blocks. A block has
    # total normalized area mass and individual length exp(-loss) times Ca.
    rng=Random(118)
    changed=total=0
    for C in (2,3,5,10):
        for M in (5,20,63):
            e=[(8*C)*2**j*log(M) for j in range(24*C)]
            for _ in range(55):
                n=rng.randrange(1,18)
                mass=[rng.random() for _ in range(n)]
                loss=[e[rng.randrange(0,7)]*rng.random() for _ in range(n)]
                costs=[sum(x*y for x,y in zip(mass,loss) if y<s+log(C))*C/(sum(mass)*s)
                       for s in e]
                assert sum(costs) <= 2*C*(1+log(C)/e[0])+1e-6
                assert min(costs)<=1/8
                changed+=costs[0]>1/8
                total+=1
    print("row cutoff tests",total,"first cutoff insufficient",changed)
    assert changed


if __name__=="__main__":
    profiles()
    budget()
    entropy()
