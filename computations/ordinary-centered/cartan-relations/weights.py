"""Character and Pieri calculations for Cartan.md, all over the integers."""
from collections import Counter
from functools import cache
from itertools import permutations
from koszul import add, powers

# Cheung, Ikenmeyer and Mkrtchyan, arXiv:1509.03944, Theorem 6(b).
K = [(14,7,2,2,0),(13,7,2,2,1),(12,7,3,2,1),(12,6,3,2,2),
     (12,5,4,3,1),(11,5,4,4,1),(10,8,4,2,1),(9,7,6,3,0)]
TARGETS = [(14,9,8,5,4),(12,9,8,7,4)]


@cache
def support(gamma):
    return sum(all(sum(v[:i])>=sum(gamma[:i]) for i in range(1,len(v)))
               for v in powers(sum(gamma),len(gamma)))


def pieri(mu,a):
    for g in powers(a,len(mu)):
        z = add(mu,g)
        if all(x<=y for x,y in zip(z[1:],mu)):
            yield z,g


def parity(x):
    return (-1)**sum(v<y for i,v in enumerate(x) for y in x[i+1:])


def shift(mu,t):
    u = tuple(m+v-j for j,(m,v) in enumerate(zip(mu,t)))
    if len(set(u))<len(u):
        return 0,()
    return parity(u),tuple(v+j for j,v in enumerate(sorted(u,reverse=True)))


def schur(a,d,base):
    """Decompose base times h_d[h_a] by Newton identities in Weyl numerators."""
    out = [Counter(base)]
    for k in range(1,d+1):
        p = Counter()
        for i in range(1,k+1):
            for m,c in out[k-i].items():
                for z in powers(a,len(m)):
                    s,w = shift(m,tuple(i*r for r in z))
                    if s:
                        p[w] += s*c
        assert all(v>=0 and v%k==0 for v in p.values())
        out.append(Counter({m:c//k for m,c in p.items() if c}))
    return out[d]


@cache
def weight(a,d,w):
    """A weight in a multiset of d monomials of degree a."""
    if d==0:
        return int(not any(w))
    ans = 0
    for z in powers(a,len(w)):
        v = w
        for i in range(1,d+1):
            v = tuple(x-y for x,y in zip(v,z))
            if min(v)<0:
                break
            ans += weight(a,d-i,tuple(sorted(v,reverse=True)))
    assert ans%d==0
    return ans//d


def mult(a,d,w,mu):
    """Extract a single Schur coefficient by a signed sum of weights."""
    rho = tuple(range(len(w)-1,-1,-1))
    ans = 0
    for p in permutations(add(rho,mu)):
        t = tuple(x+r-y for x,r,y in zip(w,rho,p))
        if min(t)>=0:
            ans += parity(p)*weight(a,d,tuple(sorted(t,reverse=True)))
    return ans


if __name__=='__main__':
    zero = (0,)*5
    x = schur(8,5,{zero:1})
    y = schur(5,8,{zero:1})
    free = schur(5,3,{mu:1 for mu in K})
    by_rank = {}
    for m in K:
        for nu,g in pieri(m,5):
            s = support(g)
            if s<=12:
                by_rank.setdefault(s,Counter())[nu] += 1
    sources = {s:schur(5,2,j) for s,j in by_rank.items()}
    for w,expected in zip(TARGETS,[(2,456,470),(1,178,241)]):
        assert x[w] == mult(8,5,w,zero)
        assert y[w] == mult(5,8,w,zero)
        assert free[w] == sum(mult(5,3,w,m) for m in K)
        assert (x[w],y[w],free[w]) == expected
        print(w,"X Y free",*expected)
        for s in sorted(sources):
            assert sources[s][w] == sum(c*mult(5,2,w,z) for z,c in by_rank[s].items())
        src = {s:p[w] for s,p in sorted(sources.items()) if p[w]}
        print("relation sources by rank up to 12",src)
        if w==TARGETS[1]:
            assert sum(src.values())==60
            assert free[w]-sum(src.values())>y[w]
            print("lower bound",free[w]-sum(src.values()),"target",y[w])
