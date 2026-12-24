"""The centered cube bound (16) and the two prefix tests of Lemma 3."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement
from math import factorial, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"nested-receivers"))
from budget import bound
assert __debug__


def sum_cost(D,prices):
    @cache
    def visit(i,t):
        if i==len(prices):
            return t
        return sum(visit(i+1,v) for v in range(t,0,-prices[i]))
    return Q(visit(0,D),D)


def cubes():
    stats=Counter()
    for k in range(3,6):
        for row in combinations_with_replacement((0,1,2,4,9,15),k-1):
            for R in (1,3,8,15):
                shifted=[2*x+R for x in row]
                L=lcm(*shifted)
                w=[2*R*(L//x) for x in shifted]
                D=k*L-sum(w)//2
                v=Q(D,k*L)
                assert v>=Q(1,k)
                p=tuple(Q(x,D) for x in w)
                cost=sum_cost(D,w)
                vol=(1+sum(p)/2)**k/(factorial(k)*prod(p))
                assert cost<=vol
                dot=sum(x*y for x,y in zip(row,p))
                ratio=Q(k**k*prod(shifted),factorial(k)*2**(k-1)*R**k)
                assert dot+vol-R==R*(ratio-1)/(k*v)
                if ratio<=1:
                    assert dot+cost<=R
                    stats["certificate at most R"]+=1
                stats["centered cube bounds"]+=1
                stats["all positive parts in row"]+=min(row)>0
                stats["at least one price above one"]+=max(p)>1
    assert min(stats.values())>0
    for key,val in sorted(stats.items()):
        print(key,val)


def high():
    cases=prefixes=last_rows=side=0
    for k in range(3,10):
        for L in (32,48,64):
            a=L**(3*k)
            B=L**(4*k)
            scale=L**(3*k-2)
            assert scale**k==B*a**(k-2)
            for m in (1,k+2):
                j=a-m*scale+1
                loss=scale//4
                assert 0<j<a and j%2
                for g in (1,2,3,L,L*L):
                    for last in sorted({0,1,g}):
                        # Rows 3 to a-2 have width j. The last two have
                        # widths j-loss and last, respectively.
                        A=a*(a+g)-B-(a-3)*j+loss-last
                        assert A>=B>=j>j-loss>=last
                        R=a-(j-last+loss)
                        u=a-j
                        assert R**2>(136*(k-1)+1)*B and u>=R-last
                        if m==1:
                            # R below the integral lower bound of (7).
                            assert R**k*factorial(k)<k**k*B*j**(k-2)
                            side+=1
                        else:
                            # R above the trial box upper bound for prices
                            # 1/L^(k+2) on axis two and 1/L^2 on all others.
                            assert L**(k+2)*L**(2*(k-2))==scale
                            assert B//L**(k+2)==scale and j//L**2<scale
                            assert R>k*scale
                        D,I,d,r,h,H1,H2=bound(2,a,g,j)
                        assert D==68 and I==r==u-7 and d==u+g and h==d//68
                        assert B-j<min(H1,H2)
                        # The proof also bounds the residual by this larger value.
                        assert (k-1)*(B-j)+a-R<min(H1,H2)
                        for l in range(3,3+g):
                            assert (l-1)*(j-loss)>l*l
                            last_rows+=1
                        prefixes+=2
                        cases+=1
    print("high width partitions",cases,"below integral lower bound",side)
    print("prefix tests",prefixes,"last-row sums",last_rows)


if __name__=="__main__":
    cubes()
    high()
