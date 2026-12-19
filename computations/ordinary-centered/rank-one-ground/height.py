"""Check the rectangular height correction before taking site invariants.
Evaluate two independent expansions at rational alphabets.
"""
from fractions import Fraction
from functools import cache
from itertools import permutations,combinations_with_replacement
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"mixed-center"))
from mixed import corrections
assert __debug__


@cache
def complete(n,u):
    if n<0:
        return 0
    if not n:
        return 1
    if not u:
        return 0
    return complete(n,u[1:])+u[0]*complete(n-1,u)


def invert(u):
    return tuple(1/j for j in u)


def expanded(x,y,u):
    v = invert(u)
    return sum(q*prod(complete(i+j,u) for i,j in zip(x,a))*
               prod(complete(i+j,v) for i,j in zip(y,b))
               for a,b,q in corrections(len(x),len(y)))


def determinant(x,y,u):
    v = invert(u)
    p,r = len(x),len(y)
    cols = range(1,p+r+1)
    rows = [[complete(d-i-r+k,u) for k in cols] for i,d in enumerate(x,1)]
    rows += [[complete(y[j-1]-j+r+1-k,v) for k in cols] for j in range(r,0,-1)]
    value = 0
    for f in permutations(range(p+r)):
        inv = sum(a>b for i,a in enumerate(f) for b in f[i+1:])
        value += (-1)**(inv+p*r)*prod(row[j] for row,j in zip(rows,f))
    return value


def shapes(n):
    return [tuple(reversed(a)) for a in combinations_with_replacement((1,2,3),n)]


def run():
    trials = surviving = signs = 0
    for p,r in ((1,2),(2,1),(1,3),(3,1),(2,2),(2,3),(3,2)):
        s = p+r-2
        for offset in (0,1):
            u = tuple(Fraction(2*i+3+offset,i+1) for i in range(s))
            for x in shapes(p):
                for y in shapes(r):
                    value = expanded(x,y,u)
                    expected = -expanded(x[:-1],y[:-1],u) if x[-1]==y[-1]==1 else 0
                    assert value==determinant(x,y,u)==expected,(x,y,u,value,expected)
                    trials += 1
                    surviving += bool(value)
                    signs += value<0
    print(trials,"rational determinant comparisons,",surviving,"nonzero,",signs,"negative")
    assert surviving==signs>0


if __name__=="__main__":
    run()
