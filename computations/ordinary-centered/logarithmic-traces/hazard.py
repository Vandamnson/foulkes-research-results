"""Exact posterior hazard, conditional path density and final-site corrections."""
from fractions import Fraction as Q
from functools import cache
from math import comb
from pathlib import Path
import sys
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'balanced-flags'))
from check import pts,dim,branch,ordered
from survival import violations,high
assert __debug__


@cache
def patterns(x,a,i,j):
    # i specified low degrees, followed by j specified high degrees.
    if i+j==0:
        return dim(x)
    return sum(patterns(y,a,max(i-1,0),j-int(i==0)) for y in branch(x)
               if (sum(x)-sum(y)>a)==(i==0))


@cache
def seq(x,a):
    if not x:
        return Q(1)
    low=[y for y in branch(x) if sum(x)-sum(y)<=a]
    den=sum(dim(y) for y in low)
    if not den:
        return Q()
    # Average the likelihood product under the sequential conditional law.
    return (1-Q(high(x,a,1),dim(x)))*sum(Q(dim(y),den)*seq(y,a) for y in low)


def main():
    shapes=cuts=post=0
    for r in range(3,8):
        for N in range(1,15):
            for x in pts(N,N,r):
                D=dim(x)
                for a in range((N+r-1)//r,x[0]+1):
                    p=Q(high(x,a,1),D)
                    forecast=sum(high(y,a,1) for y in branch(x))
                    assert Q(forecast,D)==p
                    low=[y for y in branch(x) if N-sum(y)<=a]
                    after=Q(sum(high(y,a,1) for y in low),sum(dim(y) for y in low))
                    assert after>=p
                    post+=after>p
                    v=violations(x,a)
                    B=[patterns(x,a,r-j,j) for j in range(r+1)]
                    assert all(comb(r,j)*c==v[j] for j,c in enumerate(B))
                    assert seq(x,a)==Q(B[0],D)
                    for J in range(r):
                        F=patterns(x,a,r-J,0)
                        assert sum(B[:J+1])<=F
                        assert Q(F,D)<=(1-p)**(r-J)
                        assert Q(sum(B[J+1:]),D)<=p**(J+1)
                        cuts+=1
                    L=(r+1)*a-N
                    if L>=x[0]:
                        assert sum((-1)**j*c for j,c in enumerate(B))==ordered((L,)+x,a)
                    shapes+=1
    print('Hazard, sequential likelihood and ordered patterns:',shapes,'laws,',cuts,'cuts')
    print('Strict increases of the forecast under a low step:',post)


if __name__=='__main__':
    main()

