"""Check the determinant twist of the independent profiles in Reduction §2.

The two computations are over the integers. On the mixed side enumerate
monomials with the given site weights in the symmetric powers and include
the exterior factors from the contractions. On the polynomial side average
Jacobi-Trudi traces over the weight stabilizer with the indicated sign.
"""
from collections import Counter
from functools import cache
from itertools import permutations


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def powers(d,n):
    if n==1:
        yield (d,)
    else:
        for i in range(d+1):
            yield (i,d-i)


@cache
def group(p,r,B,t,e):
    # e copies of site weight t, truncated at total negative degree B.
    parts = [Counter() for _ in range(e+1)]
    parts[0][(0,)*(p+r)] = 1
    for m in range(B+1):
        for x in powers(t+m,p):
            for y in powers(m,r):
                w = x+y
                for i in range(1,e+1):
                    for u,d in parts[i-1].items():
                        if sum(u[p:])+m<=B:
                            parts[i][plus(w,u)] += d
    return parts[e]


def mixed(p,r,B,theta):
    n = p+r
    table = {(0,)*n:1}
    for t,e in sorted(Counter(theta).items()):
        nxt = Counter()
        for u,d in table.items():
            for w,x in group(p,r,B,t,e).items():
                if sum(u[p:])+sum(w[p:])<=B:
                    nxt[plus(u,w)] += d*x
        table = nxt
    for i in range(p):
        for j in range(p,n):
            w = tuple(int(k in (i,j)) for k in range(n))
            nxt = Counter(table)
            for u,d in table.items():
                if sum(u[p:])<B:
                    nxt[plus(u,w)] -= d
            table = nxt
    return table


def coeff(tab,ka,tau):
    # Weyl alternants for either one or two variables per alphabet.
    def choices(t):
        yield t,1
        if len(t)==2:
            yield (t[0]+1,t[1]-1),-1
    return sum(x*y*tab.get(u+v,0) for u,x in choices(ka) for v,y in choices(tau))


@cache
def stabilizer(weights):
    out = Counter()
    for pi in permutations(range(len(weights))):
        if any(weights[i]!=weights[j] for i,j in enumerate(pi)):
            continue
        seen,cycles = set(),[]
        for i in range(len(weights)):
            if i in seen:
                continue
            t,j = 0,i
            while j not in seen:
                seen.add(j)
                t += 1
                j = pi[j]
            cycles.append((t,weights[i]))
        out[tuple(sorted(cycles))] += 1
    return out


@cache
def allocations(lengths,cap,m):
    # h_m for permuted letters has generating series
    # product_C (1 - u_C t^|C|)^(-1), with u_C the product of the letters.
    if m<0:
        return ()
    if not lengths:
        return () if m else ((),)
    return tuple((cap[0]-w,)+v for w in range(min(m//lengths[0],cap[0])+1)
                 for v in allocations(lengths[1:],cap[1:],m-w*lengths[0]))


def trace(label,cycles):
    lengths,weights = zip(*cycles)
    @cache
    def det(cols,cap):
        if len(cols)==1:
            return int(sum(i*j for i,j in zip(lengths,cap))==label[0]+cols[0])
        i = len(cols)-1
        ans = 0
        for k,j in enumerate(cols):
            d = label[i]-i+j
            for rem in allocations(lengths,cap,d):
                ans += (-1)**(i+k)*det(cols[:k]+cols[k+1:],rem)
        return ans
    return det(tuple(range(len(label))),weights)


def twisted(ka,tau,theta):
    f = tau[0]
    n = len(theta)
    sigma = tuple(f+x for x in ka)+(f,)*(n-len(ka)-len(tau)) + tuple(
             f-y for y in reversed(tau))
    weights = tuple(t+f for t in theta)
    assert len(sigma)==n and sum(sigma)==sum(weights)
    counts = stabilizer(weights)
    total = sum(counts.values())
    pos = neg = 0
    for cy,x in counts.items():
        u = x*trace(sigma,cy)
        pos += u
        neg += (-1)**(n-len(cy))*u
    assert pos%total==neg%total==0 and min(pos,neg)>=0
    return (neg if f%2 else pos)//total, pos!=neg


def check(n,d):
    count = nonzero = multi = sensitive = 0
    patterns = [(0,)*(n-len(u))+u for u in [(1,), (2,), (3,), (1,1),
                (1,2), (2,2), (1,1,1), (1,1,2), (1,2,2), (1,2,3)]]
    for j in patterns:
        theta = tuple(d+v for v in j)
        for tau in [(1,),(2,),(1,1),(2,1)]:
            r = len(tau)
            B = sum(tau)
            if sum(j)-d<tau[0]:
                continue
            for p in range(1,min(2,n-r)+1):
                tab = mixed(p,r,B,theta)
                for ka in powers(B+sum(theta),p):
                    if not ka[-1] or ka[0]<ka[-1] or ka[0]>n+3:
                        continue
                    a = coeff(tab,ka,tau)
                    b,diff = twisted(ka,tau,theta)
                    assert a==b,(theta,ka,tau,a,b)
                    count += 1
                    nonzero += a>0
                    multi += a>1
                    sensitive += diff
    print('sites',n,'minimum weight',d,'labels',count,'positive',nonzero,
          'multiple',multi,'sign-sensitive',sensitive)
    return count,nonzero,multi,sensitive


if __name__=='__main__':
    out = [check(n,d) for n in (3,5) for d in (0,1)]
    print('totals',tuple(map(sum,zip(*out))))
