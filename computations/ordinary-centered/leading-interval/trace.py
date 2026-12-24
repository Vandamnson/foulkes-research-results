"""Check the partial trace and reverse path bounds in Insertion (15)-(16)."""
from collections import Counter
from fractions import Fraction as R
from itertools import permutations, product
from math import factorial, prod
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import parts
assert __debug__


def dim(lam,d):
    # Weyl product in fixed rank, independent of the hook expression below.
    v=lam+(0,)*(d-len(lam))
    x=prod(R(v[i]-v[j]+j-i,j-i) for i in range(d) for j in range(i+1,d))
    assert x.denominator==1
    return int(x)


def shrink(lam):
    for i,v in enumerate(lam):
        if i+1<len(lam) and lam[i+1]==v:
            continue
        yield tuple(x for x in lam[:i]+(v-1,)+lam[i+1:] if x)


def reverse():
    total=0
    for n in range(1,11):
        for top in parts(n):
            d=2*n+1
            start=dim(top,d)
            ends=Counter({top:1})
            for b in range(1,n+1):
                new=Counter()
                for shape,count in ends.items():
                    for sh in shrink(shape):
                        new[sh]+=count
                ends=new
                ratio=R(sum(c*dim(sh,d) for sh,c in ends.items()),start)
                assert ratio<=R(factorial(n)//factorial(n-b),(d-n)**b)<=1
                total+=1
    print("reverse path sums",total)


def image(word,kind):
    # Project first m copies to symmetric or alternating tensors.
    size=len(word)
    values=Counter()
    for p in permutations(range(size)):
        inversions=sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        values[tuple(word[i] for i in p)]+=R(kind**inversions,factorial(size))
    return values


def partial_trace():
    counts=off=0
    for d in (3,4,5):
        for n in (1,2,3):
            for kind in (-1,1):
                if kind<0 and n>=d:
                    continue
                top=lambda m: (m,) if kind>0 else (1,)*m
                for branch in (0,1):
                    # Within Sym^n tensor U or wedge^n tensor U there are two
                    # Pieri summands. Compute one by permutations, one by subtraction.
                    factor=R(dim(top(n+1),d),dim(top(n),d))
                    if branch:
                        factor=d-factor
                    for w in product(range(d),repeat=n):
                        want=image(w,kind)
                        got=Counter()
                        for i in range(d):
                            for v,c in image(w+(i,),kind).items():
                                if v[-1]==i:
                                    got[v[:-1]]+=c
                        if branch:
                            got=Counter({key:d*want[key]-got[key] for key in set(got)|set(want)})
                        for v in set(got)|set(want):
                            assert got[v]==factor*want[v]
                            counts+=1
                            off+=v!=w and got[v]!=0
    print("partial trace matrix entries",counts,"nonzero off diagonal",off)
    assert off


def local_trace():
    # The first factor is another copy of U in Z. Compare traces
    # first projecting factors one and two, then across the overlapping U tensor U.
    count=0
    for d in range(2,9):
        for p,q in product((1,-1),repeat=2):
            got=R(0)
            commutator=0
            for w in product(range(d),repeat=3):
                a,b,c=w
                got+=R(1+p*(a==b)+q*(b==c)+p*q*(a==b==c),4)
                commutator+=int((c,a,b)!=(b,c,a))
            dim_p=d*(d+p)//2
            dim_q=d*(d+q)//2
            assert got==R(dim_p*dim_q,d)
            assert commutator>0 and got>0
            count+=1
    print("overlapping projections",count)


if __name__=="__main__":
    reverse()
    partial_trace()
    local_trace()
