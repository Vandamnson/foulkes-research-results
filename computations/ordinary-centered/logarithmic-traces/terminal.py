"""Exact terminal character checks by skew Jacobi-Trudi and Weyl splitting."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import prod
from pathlib import Path
import sys

root = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'balanced-flags'))
sys.path.insert(0,str(root/'second-width'))
from check import pts, dim, info, cycle
from vertices import det

assert __debug__


def skew(x, y, h):
    return det([[h[t] if (t:=a-b-i+j)>=0 else 0 for j,b in enumerate(y)]
                for i,a in enumerate(x)])


def ordinary(x,h):
    return skew(x, (0,)*len(x), h)


def minus(x,l):
    """s_x(1^l,(-1)^(r-l)), independently via Jacobi-Trudi."""
    h = [1]+[0]*(x[0]+len(x))
    for i in range(len(x)):
        for j in range(1,len(h)):
            h[j] += h[j-1] if i<l else -h[j-1]
    return ordinary(x,h)


def delta(x):
    return prod(a-b for i,a in enumerate(x) for b in x[i+1:])


def split():
    cases = bounds = 0
    for r in range(2,8):
        for size in range(0,14):
            for x in pts(size,size,r):
                _,L,_,v = info(x)
                a = [c+r-1-i for i,c in enumerate(x)]
                for l in range(1,r):
                    value = 0
                    bound = Q()
                    cross = l*(r-l)
                    for I in combinations(range(r),l):
                        J = tuple(i for i in range(r) if i not in I)
                        assert sum((x[i]-x[j])**2 for i in I for j in J) >= L*cross/r
                        p = tuple(a[i] for i in I)
                        q = tuple(a[j] for j in J)
                        odd = sum(I)-l*(l-1)//2 + sum(q)-(r-l)*(r-l-1)//2
                        factor = Q(delta(p)*delta(q), delta(range(l-1,-1,-1))*
                                   delta(range(r-l-1,-1,-1))*2**cross)
                        bound += factor
                        value += (-1)**odd * factor
                        bounds += 1
                    assert value == minus(x,l)
                    assert abs(value) <= min(dim(x),bound)
                    cases += 1
    print("Weyl splitting at signs:",cases,"characters,",bounds,"row splits")


def inside(x,cap):
    if not x:
        yield ()
        return
    for v in range(min(cap,x[0])+1):
        for z in inside(x[1:],v):
            yield (v,)+z


@cache
def marked(x,d,cycles,rest):
    """Trace on degrees above d along every site of the selected cycles."""
    if sum(x)<sum(cycles)*(d+1):
        return 0
    m=x[0]+len(x)+1
    if not cycles:
        h=[1,-1]+[0]*m
        for k in rest:
            for j in range(k,len(h)):
                h[j]+=h[j-k]
        return ordinary(x,h)
    k=cycles[0]
    h=[int(j%k==0) for j in range(m)]
    val=0
    for y in inside(x,x[0]):
        removed=sum(x)-sum(y)
        if removed%k==0 and removed>k*d:
            coeff=skew(x,y,h)
            if coeff:
                val += coeff * marked(y,d,cycles[1:],rest)
    return val


def compare():
    total = scalar = terms = moved = 0
    for n,d in [(3,4),(4,4),(5,3),(5,4),(6,3),(7,2)]:
        for p in pts(n,n,n):
            cls=tuple(i for i in p if i)
            reference=cycle(n,d,cls)
            selections=Counter()
            for bits in product(range(2),repeat=len(cls)):
                if all(bits):
                    continue
                A=tuple(i for i,c in zip(cls,bits) if c)
                B=tuple(i for i,c in zip(cls,bits) if not c)
                selections[A,B]+=1
            for lam in pts(n*d,n*d,n):
                x=lam[1:]
                v=0
                for (A,B),count in selections.items():
                    val=marked(x,d,A,B)
                    terms+=1
                    if B==(2,) and all(k==1 for k in A):
                        mean=Q(sum(x),n-1)
                        if (n-2)*(d-mean)>mean-x[-1]:
                            assert val==0
                            scalar+=1
                    if val and any(k>1 for k in A):
                        moved+=1
                    # Alternation times orientation gives one minus per cycle.
                    v+=(-1)**len(A)*count*val
                assert v==reference.get(lam,0),(n,d,lam,cls,v,reference.get(lam))
                total+=1
        cycle.cache_clear()
        marked.cache_clear()
    print('Cap formula by class:',total,'traces,',terms,'terms,',moved,'nonzero moved marks')
    print('Scalar exceptions forced to vanish:',scalar)


if __name__=='__main__':
    split()
    compare()

