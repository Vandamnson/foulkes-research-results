"""Reconstruct each proposed free summand from independent character calculations."""
import sys
from functools import cache
from collections import Counter
sys.path.insert(0,"../root-contraction")
from involution import direct, partial, coeff
from cluster import G, hw, add, mul, wedge
from full import ordinary, clean

def sum_characters(terms):
    a=()
    for b,sign in terms:
        if b:a=add(a,b,sign)
    return clean(a)

def trial(nu):
    p=sum(nu)
    L=len(nu)+2
    @cache
    def K(n,c):
        if n<L or c<2:return ()
        return clean(direct(n,c,nu))
    @cache
    def P(s,c):
        if c<2:return ()
        return sum_characters((mul(wedge(c,i),K(s-i,c)),(-1)**i)
                              for i in range(min(s-L,c+1)+1))
    @cache
    def A(s,g):
        return sum_characters((mul(wedge(s,i),P(s,g-i)),(-1)**i)
                              for i in range(min(s+1,g-2)+1))
    terms=Counter()
    cap=min(L+3,p+2)
    for s in range(L,cap+1):
        for g in range(2,cap+1):
            val=hw(A(s,g))
            if val:
                assert g<=s<=p and min(val.values())>0, (nu,s,g,val)
                terms[s-g]+=sum(val.values())
    def predicted(n,c):
        return sum_characters((mul(G(c,n-s),mul(G(s,c-g),A(s,g))),1)
                              for s in range(L,min(p,n)+1)
                              for g in range(2,min(c,s)+1))
    pairs=0
    for n,c in [(L,L+2),(L,L+3),(L+1,L+2),(L+1,L+3)]:
        assert predicted(n,c)==K(n,c)
        assert predicted(c,n)==K(c,n)
        assert min(hw(add(K(max(n,c),min(n,c)),K(min(n,c),max(n,c)),-1)).values(),default=0)>=0
        pairs+=1
    if p<=8:
        for n,c in ((L,L+2),(L+2,L)):
            assert K(n,c)==clean(ordinary(n,c,nu))
    print(nu, "through site and degree",cap,"irreducibles by shift", sorted(terms.items()), "pairs", pairs)
    partial.cache_clear()
    coeff.cache_clear()

if __name__=="__main__":
    for nu in ((3,2,1),(3,2,1,1),(3,2,2,1),(3,3,2,1),(3,3,3,2,1),
               (3,3,2,2,1,1),(4,3,2,1,1),(4,2,1,1,1)):
        trial(nu)
