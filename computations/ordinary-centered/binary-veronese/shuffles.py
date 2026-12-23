"""Kostant shuffles, cap stability, and an actual negative term at equality."""
from itertools import combinations, product, permutations
from functools import cache
from examples import add, clean, hw, wedge, mul, G, binary, ordinary
assert __debug__


def parts(n,cap,length):
    if n==0:
        yield ()
    elif length>0:
        for i in range(min(cap,n),0,-1):
            for rho in parts(n-i,i,length-1):
                yield (i,)+rho


def shuffles():
    count = internal = nzero = cases = 0
    tails = set()
    for L in range(4,8):
        for c in range(2,6):
            for n in range(7):
                for g in parts(n*c,n*c,min(n,L)):
                    gamma = (0,)+g+(0,)*(L-len(g))
                    for i,j in combinations(range(1,L+1),2):
                        v = i+j-3
                        if not v:
                            continue
                        pi = (i,j)+tuple(a for a in range(1,L+1) if a not in (i,j))
                        eta = tuple(gamma[l]+r-l for r,l in enumerate(pi,1))
                        d,nu = eta[1],eta[2:]
                        p,q = sum(nu),nu[0]
                        if not (2<=q<=c and nu[-1]>0):
                            continue
                        count += 1
                        z = nu.count(q)
                        assert v>=z and d>=-v and eta[0]-d==n*c-p-2*d>=0
                        if n==0:
                            assert v>=L-2
                            nzero += 1
                            continue
                        assert i==1 and j==v+2
                        h = gamma[j]
                        assert (nu+(0,))[v]<=h<nu[v-1]
                        rho = tuple(a-1 for a in nu[:v])+(h,)+nu[v:]
                        rho = tuple(a for a in rho if a)
                        assert g==(n*c-p-d,)+rho and d==h-v
                        assert p+2*d<=n*q
                        if v<L-2:
                            assert len(rho)==L-1 and rho.count(1)>=nu.count(1)
                            internal += 1
                            if p+q-1-z<2*(L-1)+nu.count(1):
                                assert sum(rho)<2*len(rho)+rho.count(1)
                                cases += 1
                        if p+d<=9 and len(rho)<=4:
                            tails.add((n,c,rho))
    print("shuffles",count,"zero sites",nzero,"internal",internal,"excluded by (b)",cases)
    return tails


@cache
def sites(n,c,w):
    # Cycle index after first-letter dehomogenization. Each cycle uses a
    # vector of transverse exponents of total degree at most c.
    if n==0:
        return int(not any(w))
    value = 0
    for j in range(1,n+1):
        for t in product(*(range(d//j+1) for d in w)):
            if sum(t)<=c:
                child = tuple(sorted((d-j*v for d,v in zip(w,t)),reverse=True))
                value += sites(n-j,c,child)
    value,r = divmod(value,n)
    assert not r
    return value


@cache
def centered(n,c,w):
    # Multiply by the Weyl factors involving the first letter.
    out = 0
    for eps in product(*(range(min(i,1)+1) for i in w)):
        new = tuple(sorted((d-e for d,e in zip(w,eps)),reverse=True))
        out += (-1)**sum(eps)*sites(n,c,new)
    return out


def highest(n,c,rho):
    out = 0
    for perm in permutations(range(len(rho))):
        powers = tuple(x+j-i for i,(x,j) in enumerate(zip(rho,perm)))
        if min(powers,default=0)<0:
            continue
        inv = sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
        out += (-1)**inv*centered(n,c,tuple(sorted(powers,reverse=True)))
    return out


def stability(tails):
    positive = thin = 0
    for n,c,rho in sorted(tails):
        a = highest(n,c,rho)
        b = highest(n,c+1,rho)
        assert a==b and a>=0
        positive += a>0
        if sum(rho)<2*len(rho)+rho.count(1):
            assert not a
            thin += 1
    print("stable pairs",len(tails),"positive",positive,"forced zero by shape",thin)


def obstruction():
    a,b,L = 8,11,8
    nu = (3,)+(2,)*5
    B = 7
    w = a*b-sum(nu)-2*B
    assert sum(nu)+nu[0]-1-nu.count(3)==2*(L-1)+nu.count(1)
    assert 2*B<=L*(L-2*nu[0])
    pieces = []
    for s in range(L,b+1):
        Q = ()
        for j in range(s-L+1):
            K = binary(s-j,a,L,L-2,1)
            Q = add(Q,mul(wedge(a,j),K),(-1)**j)
        pieces.append(hw(clean(mul(Q,G(a,b-s)))).get(w,0))
    S,T = ordinary(a,b,nu)[B],ordinary(b,a,nu)[B]
    assert pieces==[2,19,9,-1] and (S,T)==(1,29) and sum(pieces)==T
    print("boundary at (8,11) with B=7 and w =",w,"target",pieces,"ordinary",S,T)


if __name__=="__main__":
    stability(shuffles())
    obstruction()
