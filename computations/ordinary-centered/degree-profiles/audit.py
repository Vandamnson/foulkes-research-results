"""Independent character, counting, constant and profile checks."""
from fractions import Fraction as Q
from math import log, pi, sqrt
from collections import Counter
from characters import I
from binary import centered
from profile import partitions, lower
from functools import lru_cache


def cross_character():
    d=centered(19)
    total=0
    for (j,x,y),v in d.items():
        if j<=16:
            assert v==I(j,(x,y) if y else (x,))
            total+=1
    return total


def direct_lower(N,T):
    # Independently multiply the finite polynomials with no division.
    F=[1]+[0]*N
    out=[0]*(N+1)
    for j in range(3,T):
        G=[0]*(N+1)
        for pos,num in enumerate(F):
            if not num:
                continue
            for m in range(min(12,(N-pos)//j)+1):
                G[pos+m*j]+=num*(2*m+1)
        F=G
        if j>=6:
            for i in range(3*(j+1)+4,N+1):
                r=i-3*(j+1)-4
                out[i]+=int(-(-Q(sum(G[:r+1]),2*(r//3)+1)//1))
    return out


def direct_check():
    N,T=220,72
    assert lower(N,T)==direct_lower(N,T)
    p=[1]+[0]*N
    for j in range(1,N+1):
        for i in range(j,N+1):
            p[i]+=p[i-j]
    assert p==partitions(N)
    return N+1


def profile_test(refined=False):
    # Restrict to dimension two. Compare all eligible profile characters
    # with the actual difference of centered invariants.
    from itertools import combinations_with_replacement
    from math import comb
    count=0
    for j in range(3,10):
        sums=Counter()
        for d in combinations_with_replacement(range(1,9),j):
            if sum(d)>23 or d[-1]!=d[-2 if refined else -3]:
                continue
            v=[1]
            for deg,m in Counter(d).items():
                u=[0]*(m*deg+1)
                for w in combinations_with_replacement(range(deg+1),m):
                    u[sum(w)]+=1
                assert sum(u)==comb(m+deg,m)
                if refined and m==2 and deg==d[-1]:
                    u=[1]*(2*deg+1)
                t=[0]*(len(v)+len(u)-1)
                for i,x in enumerate(v):
                    for l,y in enumerate(u):
                        t[i+l]+=x*y
                v=t
            for y in range(sum(d)//2+1):
                rho=(sum(d)-y,y) if y else (sum(d),)
                sums[rho]+=v[y]-(v[y-1] if y else 0)
        for rho,v in sums.items():
            assert 0<=v<=I(j,rho)-I(j-1,rho),(j,rho,v)
            count+=1
    return count


def constants():
    means=[Q(sum(m*(2*m+1) for m in range(c+1)),(c+1)**2) for c in (12,3,1,1)]
    assert sum(v*(i+Q(1,2)) for i,v in enumerate(means))==Q(2447,208)
    assert sum(means)*Q(5,2)==Q(6125,208)
    M=25
    assert Q(2447*M*M+8621*M,208)+13 < Q(29,30)*14*M*M
    assert 2*log(208)>10.675 and pi*sqrt(28/3)<9.6
    assert 1.07*M-9.60-log(30*(34*M+1))>0
    s=10**4
    assert 10.675*(s/4-1)-log(360*s)>2.665*s
    c=pi/sqrt(6)
    assert (1+s/c)*0.01/0.99**2 < 0.009*s
    assert 2*c+c/(100*s)+0.009+0.002+log(200)/100<2.64
    assert (2447/16+6125/(4*s))/208 < 0.737 < 0.76*39/40
    assert 2*log(s)/s < 0.002
    assert (1+0.01+3/s)*(0.01+3/s)<0.011
    assert log(168)+128+42<256*log(2)
    return 'pass'


@lru_cache(None)
def std_count(t):
    if not t:
        return 1
    return sum(std_count(t[:i]+((v-1,) if v>1 else ())+t[i+1:])
               for i,v in enumerate(t) if i==len(t)-1 or v>t[i+1])


def tableaux():
    from monomials import partitions as shapes
    from math import comb
    cnt=0
    for h in range(9):
        for nu in shapes(h,h,h):
            # Check every corner and step in a sample strip construction.
            X,Y=10001000,9000000
            for d in range(3150,3150+h):
                x,y=(X-d+1,Y) if X-d+1>=Y else (X,Y-d+1)
                assert X>=x>=Y>=y>=h
                X,Y=x,y
            for j in range(7):
                total=0
                for eta in shapes(h+j,len(nu)+1,h+j):
                    if all((eta[i] if i<len(eta) else 0)>=v>=
                           (eta[i+1] if i+1<len(eta) else 0)
                           for i,v in enumerate(nu)):
                        total+=std_count(eta)
                assert total==comb(h+j,j)*std_count(nu)
                cnt+=1
    return cnt


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    print('Character comparisons by cycle averaging',cross_character())
    print('Indices checked by direct coefficient multiplication',direct_check())
    print('Two-letter profile bounds checked against exact gains',profile_test())
    print('Refined two-letter profile bounds',profile_test(True))
    print('Tableau and Pieri checks',tableaux())
    print('Constant checks',constants())

