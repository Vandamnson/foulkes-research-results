"""Exact evaluations using the Newton recurrence on full Schur labels."""
from pathlib import Path
from runpy import run_path
from collections import Counter
from functools import cache
from routing import triples, remove, label
assert __debug__
newton = run_path(str(Path(__file__).resolve().parents[1]/'linear-output'/'characters.py'))
pleth = newton['pleth']
centered = run_path(str(Path(__file__).resolve().parents[1]/'sum-bound'/'characters.py'))['centered']


@cache
def pieri(n, rest, sizes):
    if not sizes:
        return centered(n, rest)
    return sum(pieri(n, tuple(t for t in p if t), sizes[1:])
               for p in remove(rest, sizes[0]))


def exclusion(n, c, mu):
    assert sum(mu[:3]) < 3*(c+1) and sum(mu)+mu[0]<=n*c
    # Alternate exterior powers of the excluded site degrees. Three are
    # impossible. Two equal degrees use the odd second parts of the square.
    ans = centered(n,mu)
    for j in range(c+1,mu[0]+1):
        ans -= pieri(n-1,mu,(j,))
        for k in range(c+1,j):
            ans += pieri(n-2,mu,(j,k))
        for t in range(1,j+1,2):
            ans += pieri(n-2,mu,(2*j-t,t))-pieri(n-2,mu,(2*j-t+1,t-1))
    return ans


def L(n, cap, p):
    if n<=len(p) or p[0]<p[1]:
        return 0
    if p[0] <= cap:
        return centered(n,p)-centered(n-1,p)
    assert sum(p)+p[0] <= (n-1)*cap+1
    if n>=11:
        return exclusion(n,cap,p)-exclusion(n-1,cap,p)
    return f(n,cap,p)-f(n-1,cap,p)


def layer(n, cap, p, k):
    def div(a):
        return L(n-a,cap,(p[0]-a,)+p[1:])
    z = div(k)-div(k+1)
    assert z>=0
    return z


@cache
def f(n, a, tail):
    first = n*a-sum(tail)
    if n <= len(tail) or first < tail[0]:
        return 0
    return pleth(n, a, (first,) + tail, 0)


def mixed(i, j, mu):
    return f(i,j,mu)-f(i-1,j,mu)-f(i,j-1,mu)+f(i-1,j-1,mu)


def check(a,b,mu):
    h = 1+len(mu)
    assert sum(mu[:3]) == a+2*h-4 and a>=h and b>a
    assert mu[0] >= a+1
    low, high = f(a,b,mu), f(b,a,mu)
    assert (low, high)==(exclusion(a,b,mu),exclusion(b,a,mu))
    gain, costs = 0, Counter()
    used = Counter()
    for i in range(a+1,b+1):
        for j in range(1,a+1):
            u, z = mixed(j,i,mu), mixed(i,j,mu)
            assert z >= u >= 0
            gain += z-u
            p = mu[0]+mu[1]-i-j
            if p >= 0 and j >= h:
                for x, chi, rho in triples(i,j,mu):
                    # Ordinary lift at a cap where the restriction to positive
                    # sites is onto and Pieri makes the cap automatic.
                    rho = tuple(y for y in rho if y)
                    cap = max(rho[0], 2*sum(rho))
                    cost = f(j-2,cap,rho)-f(j-3,cap,rho)
                    assert cost >= 0
                    costs[x] += cost
                    assert cost == L(j-2,j-1,rho)
                    for k in range(j-h+1):
                        a0 = layer(j-2,j-1,rho,k)
                        cost -= a0
                        if not a0:
                            continue
                        t, s = label(p,x,k)
                        sigma = (rho[0]+x+t+i-j,)+rho[1:]
                        b0 = layer(i-2,j-t-1,sigma,i-j-s)
                        assert b0 >= a0
                        used[(x,k)] += a0
                    assert not cost
    assert gain == high-low
    print('sides',a,b,'tail',mu,'S T',low,high,
          'ordered upper costs by x',dict(sorted(costs.items())))
    print('  used by (x,k)',dict(sorted(used.items())))
    return low, gain, costs


if __name__=='__main__':
    total = Counter()
    for a, b, h, w, v in [(7,8,7,2,2),(8,9,8,2,2),(9,10,8,5,2),
                          (9,11,9,3,2),(10,11,9,3,3),(10,11,10,9,2),
                          (11,12,10,2,2)]:
        m = a+2*h-4-w-v
        s, g, z = check(a,b,(m,w)+(v,)*(h-3))
        total.update(z)
        if (a,b,h,w,v) == (10,11,9,3,3):
            assert s == g == 0
    assert total[0] and total[1]
    print('combined upper costs',dict(sorted(total.items())))
    # Height forces k <= j-h. Exhibit a nonzero valuation at that upper
    # endpoint and check its reserved quotient, including x >= 2.
    for k,x in [(0,2),(1,0),(1,2),(2,0),(2,1),(2,3),(3,0)]:
        p, g = k+x, max(x,1)
        j = p+2*k+7
        i, h = j+g, j-k
        mu = (i+j+p-2,)+(2,)*(h-2)
        rho = (k+2,)+(2,)*(h-4)
        assert any(y==x and tuple(z for z in r if z)==rho for y,chi,r in triples(i,j,mu))
        t,s = label(p,x,k)
        sigma = (rho[0]+x+t+g,)+rho[1:]
        src = layer(j-2,j-1,rho,k)
        dst = layer(i-2,j-t-1,sigma,g-s)
        assert 1==src<=dst
        print('j x k',j,x,k,'source and reserved multiplicities',src,dst)
