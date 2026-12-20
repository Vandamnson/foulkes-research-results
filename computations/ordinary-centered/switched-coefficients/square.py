"""Compute the square exchange space on the eight singular types at order five."""
from collections import Counter,defaultdict
from fractions import Fraction
from functools import cache
from itertools import permutations
from math import factorial,prod
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"cartan-relations"))
from weights import K,schur
assert __debug__

# Column 0 is the single letter, the remaining columns have degree six.
# The digits in one string describe an initial minor by its column numbers.
TABLES={
    (14,7,2,2,0): (
        '0123 1234 12 12 12 12 34 3 3 3 4 4 4 4',
        '0123 1234 12 12 13 14 24 2 3 3 3 4 4 4',
        '0123 1234 12 12 14 14 24 2 3 3 3 3 4 4',
        '0123 1234 14 14 14 14 24 2 2 2 3 3 3 3'),
    (12,7,3,2,1): ('01234 1234 123 12 12 12 34 3 3 4 4 4',),
    (10,8,4,2,1): ('01234 1234 123 123 12 12 34 34 4 4',
                    '01234 1234 123 123 14 14 24 24 3 3'),
    (9,7,6,3,0): ('0123 1234 1234 123 124 124 34 3 4',
                   '0123 1234 1234 124 124 124 34 3 3')
}
# Monomials are integers in base 8, one digit per variable, five letters per slot.
E=tuple(8**i for i in range(5))
W=8**5


def exps(x):
    return tuple(x//e%8 for e in E)


@cache
def det(I):
    def parity(p):
        return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
    return tuple((sum(E[j]*W**i for j,i in enumerate(p)),parity(p))
                 for p in permutations(I))


def high(mu,tab):
    blocks=sorted(tuple(map(int,I)) for I in tab.split())
    assert tuple(sum(i in I for I in blocks) for i in range(5))==(1,6,6,6,6)
    assert tuple(sum(len(I)>i for I in blocks) for i in range(5))==mu
    z={0:1}
    for I in sorted(blocks,key=len):
        d=defaultdict(int)
        for shift,t in det(I):
            for n,c in z.items():
                d[n+shift]+=t*c
        z={n:x for n,x in d.items() if x}
    out=Counter()
    for n,w in z.items():
        M=tuple(n//(W**i)%W for i in range(5))
        out[(M[0],)+tuple(sorted(M[1:]))]+=w
    return {M:w for M,w in out.items() if w}


@cache
def moves(t):
    return tuple((e,t-e,j) for e,j in zip(E,exps(t)) if j)


def transfer(z):
    # Differentiate in the four degree-six slots, then average all slots.
    for i in range(1,5):
        d=defaultdict(int)
        for M,c in z.items():
            for e,r,t in moves(M[i]):
                word=(M[0]+e,)+tuple(sorted(M[1:i]+(r,)))+M[i+1:]
                d[word]+=c*t
        z={m:c for m,c in d.items() if c}
    out=Counter()
    for M,c in z.items():
        assert all(sum(exps(t))==5 for t in M)
        out[tuple(sorted(M))]+=c
    return {M:w for M,w in out.items() if w}


def split(seed):
    # Pair with the fifth power of a product of five linear forms.
    rng=Random(seed)
    d={0:1}
    for j in range(5):
        b=Counter()
        for e in E:
            w=rng.randrange(-4,5)
            for n,x in d.items():
                b[n+e]+=w*x
        d=b
    return {n:z*prod(factorial(x) for x in exps(n)) for n,z in d.items()}


def rank(cols):
    piv={}
    for c in cols:
        v={i:Fraction(t) for i,t in c.items() if t}
        while v:
            i=min(v)
            x=v[i]
            if i not in piv:
                piv[i]={j:t/x for j,t in v.items()}
                break
            for j,t in piv[i].items():
                w=v.get(j,0)-x*t
                if w:
                    v[j]=w
                else:
                    v.pop(j,None)
    return len(piv)


if __name__=="__main__":
    G=schur(5,5,{(0,)*5:1})
    X=schur(6,4,{(1,0,0,0,0):1})
    assert set(TABLES)=={m for m in K if X[m]}
    tests=[split(i+100) for i in range(8)]
    print("shape  square  domain  R  HR lower  intersection bounds")
    for m in K:
        cols=[high(m,t) for t in TABLES.get(m,())]
        assert rank(cols)==len(cols)==X[m]
        rows=[transfer(c) for c in cols]
        r=rank(rows)
        e=rank([{j:sum(x*prod(d[t] for t in M) for M,x in c.items())
                 for j,d in enumerate(tests)} for c in rows])
        lo=max(0,r-G[m]+1)
        hi=min(1,r-e)
        print(m,G[m],X[m],r,e,(lo,hi),flush=True)
        assert lo==hi==int(m in (K[0],K[-1]))
        assert r-e==lo
