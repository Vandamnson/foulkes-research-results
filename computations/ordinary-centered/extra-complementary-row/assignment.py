"""Construct scalar orbit assignments in Orbits.md using integer arithmetic."""
from math import isqrt, log
from random import Random


def ceiling(a,b):
    return -(-a//b)


def parameters(T,K):
    return 8*ceiling(K,T*T),3*T+ceiling(K,T)


def cost(profile):
    return sum(i*v for i,v in profile.items())


def recode(T, K, a, profile):
    D,R = parameters(T,K)
    dstar = K+1-5*T
    assert sum(profile.values()) == a-2 and all(v>0 for v in profile.values())
    assert cost(profile) <= dstar
    r = sum(v for i,v in profile.items() if i>=T)
    excess = sum((i-T)*v for i,v in profile.items() if i>=T)
    t = T
    while r>D and excess*D<r*r:
        r -= profile.get(t,0)
        excess -= r
        t += 1
    assert T <= t < 2*T
    assert r == sum(v for i,v in profile.items() if i>=t)
    assert excess == sum((i-t)*v for i,v in profile.items() if i>=t)
    kept = {i:v for i,v in profile.items() if i<t}
    l = len(kept)
    s = min(T,isqrt(T*(r+1)))//4
    removed = s if l<s else 0
    rem = removed
    for i in sorted(kept):
        u = min(rem,kept[i]-1)
        kept[i] -= u
        rem -= u
        if rem==0:
            break
    assert rem==0
    low = 4*l<T
    available = (i for i in range(3*T) if i not in kept)
    result = kept.copy()
    for _ in range(removed):
        level = next(available)
        result[level] = 1
        assert level<l+s
    nc = ceiling(r,D)
    for j in range(nc):
        level = next(available) if low else t+j
        assert level not in result and level<9*T//4
        assert not low or 4*level<9*T//4
        result[level] = min(D,r-j*D)
    result[9*T//4] = result[9*T//4+1] = 1
    assert len(result) == l+removed+nc+2
    assert sum(result.values()) == a
    m = l+removed+r
    assert isqrt(T)//4 <= l+removed <= m <= R
    assert nc<=m//D+2
    assert cost(result) <= K-2 and max(result)<=4*T
    direct = (l+removed+r/D+3+l+removed)*log(2)
    if r:
        direct += r*(2+log(1+K/(r*r)))
    # The test includes smaller m than in the theorem for stress.
    if m >= 42:
        assert direct+m+r*log(D) + m*log(m/(512*D*R)) <= -0.7*m
    return low,removed>0,t-T,nc


def run():
    rng = Random(719138)
    cases = low = peeling = moved = blocks = longest = 0
    for T in (1024,1501,2048,3001,4096):
        for K in (T*T//8,T*T,T*T+1,5*T*T,23*T*T,384*T*T):
            D,R = parameters(T,K)
            a = 512*D*R
            for i in range(120):
                remaining = K+1-5*T
                profile = {}
                if i%3==1:
                    for z in range(1,ceiling(T,4)):
                        if z>remaining:
                            break
                        profile[z] = 1
                        remaining -= z
                if i%4==1:
                    # Mass starting exactly at the tentative cutoff.
                    for z in range(T,2*T):
                        v = min(remaining//z,D)
                        if not v:
                            break
                        profile[z] = v
                        remaining -= z*v
                elif i%4==2:
                    v = remaining//T
                    if v:
                        profile[T] = v
                elif i%4==3:
                    for z in rng.sample(range(T,6*T),rng.randrange(1,120)):
                        v = min(remaining//z,rng.randrange(1,2*D))
                        if v:
                            profile[z] = v
                            remaining -= z*v
                profile[0] = a-2-sum(profile.values())
                is_low,peel,h,n = recode(T,K,a,profile)
                cases += 1
                low += is_low
                peeling += peel
                moved += int(h>0)
                blocks += int(n>1)
                longest = max(longest,h)
    assert 0 < low < cases and min(peeling,moved,blocks)>0
    print("assignments",cases,"few low classes",low,"anchor removals",peeling)
    print("cutoff increased",moved,"maximum increase",longest)
    print("at least two high blocks",blocks)


if __name__=="__main__":
    run()
