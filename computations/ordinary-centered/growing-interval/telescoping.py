"""Check the summed cap charge with changing ranks by two exact formulas."""
from math import comb, prod
from fractions import Fraction as Q
from functools import cache
from alternants import determinant

assert __debug__


@cache
def complete(L,n):
    h=[1]+[0]*n
    for v in range(L+1):
        for i in range(1,n+1):
            h[i]+=h[i-1]<<v
    return h


def value(pi,L):
    # Jacobi-Trudi at 1,2,...,2^L and then scalar rescaling to x=1/2.
    if not pi:
        return Q(1)
    h=complete(L,pi[0]+len(pi))
    M=[[h[v+j-i] if v+j>=i else 0 for j in range(len(pi))]
       for i,v in enumerate(pi)]
    return Q(determinant(M),1<<(L*sum(pi)))


def check(m,base,e):
    F=m+2**m+2
    x=Q(1,2)
    total=0
    ratio=Q(1)
    paid=0
    for j in range(m+1):
        if (base+j)%2:
            continue
        k=comb(m,j)
        pi=tuple(sorted((1+(i+2*j)%4 for i in range(min(k,m+1))),reverse=True))
        L=F-j
        total+=sum(pi)
        actual=value(pi,L+e)/value(pi,L)
        predicted=Q(1)
        for step in range(e):
            for i,v in enumerate(pi):
                lower=L+step+1-i
                assert lower>=F-m-2**m
                factor=(1-x**(lower+v))/(1-x**lower)
                assert factor-1<=v*(1-x)*x**lower/(1-x**lower)
                predicted*=factor
                paid+=1
        assert predicted==actual
        ratio*=actual
    floor=F-m-2**m
    charge=(1-x)*x**floor/(1-x**floor)
    assert 1<=ratio<=(1+charge)**(e*total)
    return paid,total


def main():
    tests=rows=0
    for m in (0,1,3,5,7,8,9,10):
        for base in (0,1):
            for e in (1,2,5):
                n,s=check(m,base,e)
                tests+=1
                rows+=n
        print("columns",m,"largest possible rank",comb(m,m//2))
    for L in (3,8,21,60,150):
        for r in (1,2,L-1,L,L+1,L+2):
            ratio=value((r-1,),L+1)/value((r,),L)
            assert ratio==(1-Q(1,2)**r)/(1-Q(1,2)**(L+1))
            assert (ratio<1)==(r<=L) and (ratio>1)==(r>L+1)
    print("summed cap comparisons",tests)
    print("one-row cap changes",rows)
    print("changes at the empty subset including sign controls",30)


if __name__=="__main__":
    main()
