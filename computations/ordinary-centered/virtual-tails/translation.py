"""Exact checks for virtual translation, restrictions, and content bounds."""
from math import comb,factorial,prod
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'rectangular-labels'))
from normalization import det
from cycle import part
assert __debug__


@cache
def schur(rho,positive,subtracted=()):
    h=[1]+[0]*(rho[0]+len(rho)-1 if rho else 0)
    for u in positive:
        for j in range(1,len(h)):
            h[j]+=u*h[j-1]
    for u in subtracted:
        for j in reversed(range(1,len(h))):
            h[j]-=u*h[j-1]
    def entry(i,j):
        k=rho[i]-i+j
        return h[k] if 0<=k<len(h) else 0
    return Q(det([[entry(i,j) for j in range(len(rho))] for i in range(len(rho))]))


@cache
def std(rho,nu=()):
    if rho==nu: return 1
    if not contains(rho,nu): return 0
    total=0
    for i,x in enumerate(rho):
        if i+1==len(rho) or rho[i+1]<x:
            total+=std(rho[:i]+((x-1,) if x>1 else ())+rho[i+1:],nu)
    return total


def contains(rho,nu):
    return len(rho)>=len(nu) and all(x>=y for x,y in zip(rho,nu))


def recover(values):
    # Interpolate on consecutive integers by forward differences.
    base=[Q(1)]
    result=[Q(0)]*len(values)
    for i in range(len(values)):
        for j,x in enumerate(base):
            result[j]+=values[0]*x
        values=[y-x for x,y in zip(values,values[1:])]
        base=[(x-i*y)/(i+1) for x,y in zip([Q(0)]+base,base+[Q(0)])]
    return result


def main():
    low=zero=miss=mgf=branches=0
    for M in range(1,7):
        for m in range(9):
            for rho in part(m,m):
                P=tuple((5*i+2)%11-4 for i in range(M+2))
                T=(4,-2)
                got=recover([schur(rho,tuple(1+x*z for z in P),
                                      tuple(1+x*z for z in T)) for x in range(m+1)])
                J=schur(rho,(1,)*M)
                for k in range(min(m,M)+1):
                    want=0
                    if J:
                        total=0
                        for nu in part(k,k):
                            if not contains(rho,nu): continue
                            w=Q(std(nu)*std(rho,nu),std(rho))
                            total+=w
                            want+=J*comb(m,k)*w*schur(nu,P,T)/schur(nu,(1,)*M)
                        branches+=1
                        assert total==1
                    assert got[k]==want,(M,rho,k,got[k],want)
                    low+=1
                    zero+=int(not J)
                if not J:
                    miss+=int(any(got[M+1:]))
                    continue
                for s in range(1,M+1):
                    t=Q(M,2*(m+1))
                    true=schur(rho,(1+t,)*s+(1,)*(M-s))/J
                    assert true<=(1-m*t/M)**(-s)
                    mgf+=1
    assert miss
    print('Virtual Schur coefficients through rank:',low,'including',zero,'oversize zeros')
    print('Normalized branching checks:',branches,'tableau moment bounds:',mgf)
    print('Oversize shapes with nonvanishing higher terms:',miss)


if __name__=='__main__':
    main()

