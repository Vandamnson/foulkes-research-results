"""Check the coefficients with marked cap errors on both sides of the integral.
All upper letters equal 1. The positive rules use the polynomial extension in k.
"""
from fractions import Fraction as Q
from math import comb,factorial as fac,prod
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'signed-integral'))
from reassembly import choices,part,dim,root_table,integer_weight_trace
assert __debug__


@cache
def integrate(values,r):
    # scalar simplex, volume density t^(r-1)/(r-1)!
    poly=[Q(1)]
    for value in values:
        poly=[a*value-b for a,b in zip(poly+[0],[0]+poly)]
    return sum(x/(j+r) for j,x in enumerate(poly))/fac(r-1)


def check(n,r,d,beta,pi,row,s):
    def ext(k): return dim(r,d-k,True)
    def err(k): return dim(r,d-k)-ext(k)
    D=ext(0)
    F=pi.count(1)
    M=F-r
    assert 0<s<=M
    original=Q(comb(F,s)*sum(c*
            prod(dim(r,d-k) if l>1 else ext(k) for l,k in zip(pi[:-s],v[:-s]))*
            prod(err(k) for k in v[-s:]) for v,c in row),D**n)
    total=Q()
    # Select the final s marked slots and set their minimum values to d+r.
    active=pi[:-r]
    for indices in choices(active,sum(beta)-s*(d+r)):
        k=indices[:-s]+tuple(x+d+r for x in indices[-s:])
        marks=prod(Q(err(x),D) for x in k[-s:])
        cycles=tuple(sorted((i,j) for i,j in zip(active,k) if j))
        trace=integer_weight_trace(beta,cycles)
        if not trace: continue
        moved=prod(Q(dim(r,d-j),D**i) for i,j in zip(active,k) if i>1)
        fixed=tuple(sorted(Q(ext(j),D) for i,j in zip(active[:-s],k[:-s]) if i==1))
        assert len(fixed)==M-s
        total+=trace*marks*moved*integrate(fixed,r)
    rhs=total*comb(M,s)*Q(fac(F),fac(M))
    return original,rhs


def main():
    count=nonzero=moved=multiple=0
    for n,r in [(5,2),(7,2),(7,3),(8,3)]:
        for m in range(3,7):
            for beta in part(m,m):
                if len(beta)>n-r or beta[0]<r+1: continue
                for pi,row in root_table(n,r,beta).items():
                    M=pi.count(1)-r
                    for d in (1,2):
                        for s in range(1,min(m//(d+r),M)+1):
                            if m-s*(d+r)>M-s: continue
                            old,new=check(n,r,d,beta,pi,row,s)
                            assert old==new,(n,r,d,beta,pi,s,old,new)
                            count+=1
                            if old:
                                nonzero+=1
                                moved+=int(len(pi)<n)
                                multiple+=int(s>=2)
            root_table.cache_clear()
    assert moved and multiple
    print('Exact marked profile checks:',count,'nonzero:',nonzero)
    print('Nonzero with moved points:',moved,'with multiple marks:',multiple)


if __name__=='__main__':
    main()
