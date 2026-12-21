"""Exact two-letter translation complexes, with a finite cap in every group."""
from collections import Counter
from functools import cache
from itertools import combinations
from math import gcd
from caps import partitions, plethysm, interlace


@cache
def sites(lo,b,n,x,y,last=(0,0)):
    if n==0:
        return ((),) if x==y==0 else ()
    if min(x,y)<0 or not n*lo<=x+y<=n*b:
        return ()
    return tuple(((i,j),)+w
                 for i in range(last[0],min(b,x)+1)
                 for j in range(max(lo-i,0),min(y,b-i)+1)
                 if (i,j)>=last
                 for w in sites(lo,b,n-1,x-i,y-j,(i,j)))


def rank(vectors):
    # Sparse elimination over Q by primitive integer rows.
    basis = {}
    for z in vectors:
        z = dict((k,v) for k,v in z.items() if v)
        while z:
            j = max(z)
            if j not in basis:
                basis[j] = z
                break
            y = basis[j]
            old = z[j]
            z = {i:z.get(i,0)*y[j]-old*y.get(i,0) for i in y.keys()|z.keys()}
            z = {i:v for i,v in z.items() if v}
            g = gcd(*z.values())
            if g>1:
                z = {i:v//g for i,v in z.items()}
    return len(basis)


def differential(lo,w,S):
    out = Counter()
    for pos,pair in enumerate(w):
        if sum(pair)<=lo:
            continue
        for i,a in enumerate(pair):
            if not a or i in S:
                continue
            new = list(pair)
            new[i] -= 1
            arg = tuple(sorted(w[:pos]+w[pos+1:]+(tuple(new),)))
            target = tuple(sorted(S+(i,)))
            out[arg,target] += a*(-1)**target.index(i)
    return out


@cache
def dims(lo,b,n,x,y):
    out = []
    prev = 0
    for q in range(3):
        domain = [(w,S) for S in combinations(range(2),q)
                  for w in sites(lo,b,n,x-(0 in S),y-(1 in S))]
        nxt = rank(differential(lo,w,S) for w,S in domain)
        dim = len(domain)-prev-nxt
        assert dim>=0
        out.append(dim)
        prev = nxt
    return tuple(out)


def highest(lo,b,n,rho,q):
    x,y = (rho+(0,0))[:2]
    d = dims(lo,b,n,x,y)[q]-dims(lo,b,n,x+1,y-1)[q]
    assert d>=0
    return d


def exterior(rho,l):
    x,y = (rho+(0,0))[:2]
    for rows in combinations(range(2),l):
        a,c = x-(0 in rows),y-(1 in rows)
        if a>=c>=0:
            yield tuple(i for i in (a,c) if i)


def test():
    count = Counter()
    witness = None
    for b,n in [(3,4),(4,4),(4,5),(5,5),(6,5),(6,6),(7,5)]:
        stop = min(13,(n-1)*b//2)
        parts = [list(partitions(i,2)) for i in range(stop+1)]
        top = plethysm(n,b,parts)
        bot = plethysm(n-1,b,parts)
        for mu,val in top.items():
            if len(mu)!=2:
                continue
            actual = val-bot[mu]
            assert actual==highest(1,b,n,mu,0)
            kernel = losses = 0
            for rho in interlace(mu):
                v = n-sum(mu)+sum(rho)
                if not 0<=v<=n:
                    continue
                k = highest(2,b,v,rho,0)
                loss = highest(2,b,v,rho,1)
                # (14) has only r=0 and r=1 in rank two.
                bound = highest(0,b,v,rho,1)
                if v:
                    for l in (0,1):
                        for eta in exterior(rho,l):
                            bound += highest(0,b,v-1,eta,2)
                assert 0<=loss<=bound, (b,v,rho,loss,bound)
                kernel += k
                losses += loss
                count["resolution bounds"] += 1
                count["nonzero H1"] += loss>0
                count["strict resolution bounds"] += loss<bound
            assert kernel-losses<=actual<=kernel
            if actual<kernel:
                count["loss needed"] += 1
                if witness is None or actual>0 and not witness[-1]:
                    witness = (b,n,mu,kernel,losses,actual)
            count["increments"] += 1
    assert min(count.values())>0 and witness
    for k in sorted(count):
        print(k, count[k])
    print("Example b n mu graded H0 sum H1 sum actual increment", witness)


if __name__=="__main__":
    test()
