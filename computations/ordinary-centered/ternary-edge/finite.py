"""Check the refined finite cost directly against ordinary multiplicities."""
from collections import Counter
from fractions import Fraction
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ternary-exterior'))
from check import minimum, reference
from cluster import parts
assert __debug__


@cache
def costs(n,p,q):
    if n == 0:
        return (0,0)
    return minimum(n,p,q)


@cache
def slopes(n):
    # Old criterion needs 1 <= slope <= n-1. Between two consecutive
    # breakpoints F_(n-1) is linear. Include every possible crossing.
    return sorted({Fraction(i,j) for i in range(1,n)
                   for j in range(1,i+1)})


def grid(a,b,r,limit,tail_limit):
    for size in range(r,tail_limit+1):
        for nu in parts(size):
            if not nu or nu[0]<r or len(nu)>a-2:
                continue
            dev = tuple(abs(x-r) for x in nu[1:])+(r,)*(a-2-len(nu))
            if sum(dev)>limit:
                continue
            for B in range(nu[0],(a*b-size)//2+1):
                yield (a*b-size-B,B)+nu, dev


def main():
    totals = Counter()
    example = None
    for a,b,r,limit,tail in ((4,5,1,2,8),(5,6,1,3,9),(6,7,1,3,10),
                             (6,8,1,3,10),(5,6,3,3,11),(7,8,1,3,11),
                             (8,9,1,4,12),(9,10,1,5,12),(10,11,1,5,13)):
        ctr = Counter()
        for lam,dev in grid(a,b,r,limit,tail):
            A,B,q = lam[:3]
            M,Q = B-r,q-r
            N = a-sum(dev)
            if N<2:
                continue
            old = False
            refined = []
            forbidden = False
            charged = False
            for xi in slopes(N):
                p,v = xi.numerator, xi.denominator
                F,c = costs(N,p,v)
                assert c>=p
                base = F-c+v*(a-r+1)
                order = M*v+Q*p
                old |= order<base
                C = costs(max(dev,default=0),p,v)[1]
                if c<max(2*C+v,C+p):
                    continue
                E = sum(costs(d,p,v)[0] for d in dev)
                charged |= E>0
                forbidden |= order<F+E
                if order<base+E:
                    refined.append((xi,order,base,E))
            S = reference(lam,a,b)
            ctr['diagrams'] += 1
            if forbidden:
                assert S==0
                ctr['support-exclusions'] += 1
            A0 = a*a-(a*b-A)
            if A0<B:
                continue
            diag = reference((A0,)+lam[1:],a,a)
            ctr['changed-with-charge'] += charged and S!=diag
            if not refined:
                continue
            T = reference(lam,b,a)
            assert diag==S<=T, (lam,r,diag,S,T)
            ctr['finite'] += 1
            ctr['positive'] += S>0
            ctr['beyond-old'] += not old
            ctr['positive-beyond-old'] += not old and S>0
            if not old and S>0 and example is None:
                xi,order,base,E = refined[0]
                example = (a,b,r,lam,str(xi),order,base,E,diag,S,T)
        print('a b r',a,b,r,'finite',ctr['finite'],'beyond-old',
              ctr['beyond-old'],'positive-beyond-old',ctr['positive-beyond-old'])
        totals.update(ctr)
    for name,num in sorted(totals.items()):
        print(name,num)
    print('a b r lambda slope scaled-cost old-bound extra diagonal S T',example)
    assert all(totals[k]>0 for k in ('finite','positive','support-exclusions',
                                     'changed-with-charge','positive-beyond-old'))


if __name__=='__main__':
    main()
