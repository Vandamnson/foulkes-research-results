"""Check the multiset factor and Weyl factors without floating point."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import prod
from random import Random
from functools import cache


def dim(shape,n):
    u=list(shape)+[0]*(n-len(shape))
    # Integer determinant-free Weyl formula.
    h=prod(u[i]-u[j]+j-i for i,j in combinations(range(n),2))
    d=prod(j-i for i,j in combinations(range(n),2))
    assert h%d==0
    return h//d


@cache
def ways(first,n,total):
    if n==1:
        return int(total>=first)
    answer=0
    for w in product(*(range(x+1) for x in total)):
        if w<first:
            continue
        if n*w[0]>total[0]:
            break
        answer+=ways(w,n-1,tuple(l-j for j,l in zip(w,total)))
    return answer


def multisets():
    trials=0
    above=0
    for a in range(2,6):
        for r in range(2,6):
            for c in combinations_with_replacement(range(1,5),r-1):
                number=ways((0,)*(r-1),a,c)
                p=prod(F(j+a,a) for j in c)
                if p<a:
                    continue
                trials+=1
                assert number<=(2*p/a*3**r)**a
                if min(c)>=a:
                    u=F(prod(c),a**r)
                    assert p/a<=2**(r-1)*u
                    assert number<=(6**r*u)**a
                    above+=1
    print("Multiset inequalities, including upper rows at least a",trials,above)


def dimension():
    rng=Random(19)
    cases=ties=tail=0
    for a in range(4,13):
        n=3*a
        for r in range(2,a+1):
            for _ in range(12):
                top=sorted((rng.randrange(10*a,16*a) for _ in range(r)),reverse=True)
                if cases%2:
                    top[0]=top[1]
                lower=sorted((rng.randrange(0,2*a+1) for _ in range(a-r)),reverse=True)
                cut=[(v+1)//2 for v in top]
                good=n-r-sum(x>a for x in lower)
                bound=F(prod(top),(4*n)**r)**good
                assert dim(cut+lower,n)>=dim(lower,a)*bound
                cases+=1
                ties+=top[0]==top[1]
                tail+=good<n-r
    print("Weyl inequalities, leading ties, skipped lower factors",cases,ties,tail)


if __name__=="__main__":
    multisets()
    dimension()
