"""Check the allocation argument, including mandatory replacements and their signs."""
from math import prod
from itertools import combinations,combinations_with_replacement
from collections import Counter
from functools import cache
from random import Random
from fractions import Fraction
assert __debug__


def alloc(a,g,t):
    assert t>=max(5,g+2) or (t,g)==(4,1)
    count=Counter()
    for ell in range(t+1):
        for r in combinations_with_replacement(range(a),t-ell):
            count['profiles']+=1
            for j in range(2,min(g,a)+1):
                assert sum(t-r.count(i)<=j for i in range(a))<j
            for p in range(a):
                if t-r.count(p)>1:
                    continue
                count['single']+=1
                # Signed maximal minors indexed by their omitted column.
                # The first ell factors are full determinants.
                V=(-1,)*ell+r
                must=[h for h,i in enumerate(V) if i!=p]
                assert len(must)<=1
                n=V.count(p)
                for k in range(min(a-1,n)+1):
                    for I in combinations([v for v in range(a) if v!=p],k):
                        z=tuple(sorted(I+(p,)*(n-k)+tuple(v for v in r if v!=p)))
                        assert all(z.count(i)<=2 for i in range(a) if i!=p)
                        if z.count(p)==t:
                            assert r==z and k==ell==0
                        if z.count(p)==t-1 and r.count(p)!=t:
                            assert r==z and k==0
                        count['choices']+=1
    print("a g t",a,g,t,"profiles, single changes, outputs",
          count['profiles'],count['single'],count['choices'])


def coordinates(a,g,t):
    # Direct determinants under v_i -> v_i + h_i v_p at all other columns
    # while making the original column p equal to h_p v_p.
    rng=Random(200*a+g)
    X=tuple(tuple(rng.randrange(-9,10) for _ in range(a)) for _ in range(a))
    @cache
    def det(W):
        if not W:
            return 1
        return sum((-1)**(len(W)-1-i)*X[j][len(W)-1]*det(W[:i]+W[i+1:])
                   for i,j in enumerate(W))
    def factor(v):
        return tuple(i for i in range(a) if i!=v)
    for v in range(-1,a):
        assert det(factor(v))
    tested=0
    for p in range(a):
        for exc in range(-2,a):
            if exc==p:
                continue
            U=(p,)*t if exc==-2 else (p,)*(t-1)+(exc,)
            below=Counter({0:1})
            for v in U:
                rows=factor(v)
                if p in rows:
                    E={1<<p:det(rows)}
                else:
                    E={0:det(rows)}
                    for k,i in enumerate(rows):
                        z=det(rows[:k]+(p,)+rows[k+1:])
                        assert z==(-1)**abs(p-i-1)*det(factor(i))
                        E[1<<i]=z
                new=Counter()
                for i,c in below.items():
                    for j,w in E.items():
                        if not (i&j):
                            new[i|j]+=w*c
                below=new
            must=int(exc!=-2)
            assert below[must<<p]==prod(det(factor(i)) for i in U)
            # Direct vs. exchanged Y derivatives at the distinguished slot.
            n=a+g-must
            ratio=Fraction(prod(range(n-(g-must)+1,n+1)),prod(range(n-g+1,n+1)))
            assert ratio==Fraction(1,a**must)
            tested+=1
    print("a g t",a,g,t,"signed determinant and degree tests",tested)


if __name__=="__main__":
    for x in [(5,1,4),(6,2,5),(7,3,5),(8,4,6),(8,5,7)]:
        alloc(*x)
        coordinates(*x)
    # A sharp obstruction to discarding every double exchange at t=4.
    r=(0,0,1,1)
    assert all(4-r.count(i)<=2 for i in (0,1))
    print("t=4 gap=2 allows two exchanged positions in the support count")
