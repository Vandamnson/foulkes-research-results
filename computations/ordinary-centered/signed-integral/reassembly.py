"""Finite, exact specialization of the reassembled simplex formula at equal letters."""
from pathlib import Path
from fractions import Fraction as Q
from math import prod,factorial as fact
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'virtual-tails'))
from cycles import part,dim,root_table
from rank import integer_weight_trace
assert __debug__


@cache
def simplex(klist,d,r):
    # Integrate prod(D(d-k)/D(d)-s) in the scalar s=sum t_i.
    D=dim(r,d)
    poly=[Q(1)]
    for k in klist:
        ratio=Q(dim(r,d-k),D)
        poly=[a*ratio-b for a,b in zip(poly+[0],[0]+poly)]
    return sum(p/(j+r) for j,p in enumerate(poly))/fact(r-1)


def choices(pi,m):
    if not pi:
        if not m: yield ()
        return
    for k in range(m//pi[0]+1):
        for t in choices(pi[1:],m-k*pi[0]):
            yield (k,)+t


def test(n,d,r,beta,pi,row):
    D=dim(r,d)
    old=Q(sum(c*prod(dim(r,d-k) for k in counts) for counts,c in row),D**n)
    F=pi.count(1)
    M=F-r
    active=pi[:-r]
    rhs=Q()
    for k in choices(active,sum(beta)):
        cycles=tuple(sorted((i,j) for i,j in zip(active,k) if j))
        trace=integer_weight_trace(beta,cycles)
        if not trace: continue
        moved=prod(Q(dim(r,d-j),D**i) for i,j in zip(active,k) if i>1)
        fixed=tuple(sorted(j for i,j in zip(active,k) if i==1))
        assert len(fixed)==M
        rhs+=trace*moved*simplex(fixed,d,r)
    rhs*=Q(fact(F),fact(M))
    return old,rhs


def main():
    count=moving=over=diff=0
    for r,n in [(2,5),(2,6),(3,7),(3,8),(3,9)]:
        N=n-r
        for m in range(1,5):
            for beta in part(m,m):
                if len(beta)>N: continue
                for pi,row in root_table(n,r,beta).items():
                    M=pi.count(1)-r
                    if M<0: continue
                    for d in (1,2,5):
                        a,b=test(n,d,r,beta,pi,row)
                        if M>=m:
                            assert a==b,(n,d,r,beta,pi,a,b)
                            count+=1
                            moving+=int(len(pi)<n)
                        else:
                            over+=1
                            diff+=int(a!=b)
    assert moving and diff
    print('Exact root-cycle versus simplex checks:',count,'nonidentity:',moving)
    print('Beyond degree guarantee:',over,'differences:',diff)


if __name__=='__main__':
    main()

