"""Finite two-site inequality with one vector letter. No asymptotic assumptions."""
from functools import cache
from itertools import permutations
from caps import lists, normal, orbits


@cache
def weight(L,cap,s,p):
    if min(s,p)<0:
        return 0
    f = orbits(normal((s,p)),1,cap)
    return f[L] if len(f)>L else 0


def ordinary(n,f,m,p):
    # Full GL(3) alternation at (nf-m-p,m,p), relative to the first letter.
    assert n*f-m-p>=m>=p
    v = 0
    for perm in permutations((2,1,0)):
        i = m+1-perm[1]
        k = p-perm[2]
        if min(i,k)<0:
            continue
        sign = (-1)**sum(x<y for j,x in enumerate(perm) for y in perm[j+1:])
        v += sign*sum(orbits(normal((i,k)),1,f)[:n+1])
    return v


def rank_bound(L,b,B,m,p):
    assert 4<=B<=b and B%2==0
    def wt(s,k):
        return sum(weight(L,B//2-1,s-B+j,k-j) for j in range(min(B,k)+1))
    supply = wt(m,p)-wt(m+1,p-1)
    ranks = sum(weight(L,b,m-B-max(0,b+1-B-k),p-k) for k in range(p+1))
    assert supply>=0
    return supply,ranks


def check():
    total = useful = charged = strict = 0
    for a in range(4,10):
        L = a-1
        for b in [2*a,2*a+2]:
            for p in range(1,a+4):
                for m in range(max(p,a+1),min(3*a+1,2*b-p+1)):
                    assert 2*(m+p)<=a*b
                    increment = ordinary(a+1,b,m,p)-ordinary(a,b,m,p)
                    assert increment>=0
                    z = sum(lists(m-a-1,(p,),b,True,False)[:a+1])
                    for B in range(4,b+1,2):
                        supply,ranks = rank_bound(L,b,B,m,p)
                        lo = supply-ranks
                        assert lo<=increment
                        total += 1
                        useful += lo>0
                        charged += ranks>0 and lo>0
                        strict += lo>z
    print("Tests, positive bounds, positive with loss, exceed cap cost",total,useful,charged,strict)
    for a in [11,14,20,32]:
        b,m,p = 2*a,a+1,a+1
        z = sum(lists(0,(p,),b,True,False)[:a+1])
        gain,r,B = max((*rank_bound(a-1,b,B,m,p),B) for B in range(4,b+1,2))
        low = gain-r-z
        S,T = ordinary(a,b,m,p),ordinary(b,a,m,p)
        inc = ordinary(a+1,b,m,p)-S
        assert 0<low<=inc-z<=T-S
        print("a b m p B supply loss Z lower actual increment S T gap")
        print(a,b,m,p,B,gain,r,z,low,inc,S,T,T-S)


if __name__=="__main__":
    check()
