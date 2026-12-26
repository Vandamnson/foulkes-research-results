"""Fermat evaluations and polarizations of the coefficient tensors."""
from itertools import permutations,product
from math import factorial,prod
from functools import cache
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'staged-lift'))
from core import det,point,basis
assert __debug__


def groups(d,p):
    if d==3 and p==2:
        return ((0,2,4),(0,2,4),(1,3,5),(1,3,5))
    assert d<=2**(p-1)
    return tuple(tuple(2*i+((i>>bit)&1)^j for i in range(d))
                 for bit in range(p) for j in (0,1))


def D(vals,sets):
    return prod(det(tuple(vals[k] for k in group)) for group in sets)


def sample(d,p):
    # Enumerate the first zero-bit determinant by its nonzero permutations,
    # assign other fixed slots freely, and test each differentiated argument.
    sets=groups(d,p)
    B=basis(d)
    v=tuple((-1)**i*(i+1) for i in range(d))
    fermat=gradient=0
    for free in (None,*range(2*d)):
        first=next(group for group in sets if free not in group)
        extra=[i for i in range(2*d) if i not in first and i!=free]
        total=0
        for chosen in permutations(B):
            slots=[v]*(2*d)
            for j,w in zip(first,chosen): slots[j]=w
            for more in product(B,repeat=len(extra)):
                for j,w in zip(extra,more): slots[j]=w
                value=D(slots,sets)
                if free is None and value:
                    assert value==1
                    if (d,p)!=(3,2):
                        assert all(slots[2*i]==slots[2*i+1] for i in range(d))
                total+=value
        if free is None: fermat=total
        else: gradient+=total
    assert fermat==factorial(d)**(2 if (d,p)==(3,2) else 1)
    assert gradient==2*fermat*sum(x**p for x in v)
    print("d p",d,p,"Fermat",fermat,"derivative",gradient)


def power(covectors,caps,q):
    # Coefficient in Psi(sum x_i v_i)^R at the Fermat functional.
    # Omit common positive polarization factors and normalization of Psi.
    n=len(covectors)
    base=Counter()
    for m in product(*(range(min(x,q)+1) for x in caps)):
        if sum(m)!=q: continue
        coef=factorial(q)//prod(factorial(x) for x in m)
        base[m]=coef*sum(prod(v[j]**k for v,k in zip(covectors,m))
                         for j in range(q+1))
    assert sum(caps)%q==0
    A={(0,)*n:1}
    for _ in range(sum(caps)//q):
        B=Counter()
        for a,z in A.items():
            for b,c in base.items():
                m=tuple(x+y for x,y in zip(a,b))
                if all(i<=j for i,j in zip(m,caps)): B[m]+=z*c
        A=B
    return A[tuple(caps)]


def independent():
    # q=2, six ordinary slots in two types of three. Symmetrize the
    # squared determinant test over each type, even across groups.
    q,d=2,3
    caps=(3,3,3,3,3,3)
    def pair(v):
        first=power(v,caps,q)
        rest=power(v,(1,)*6,q)
        second=0
        for A in permutations(v[:3]):
            for B in permutations(v[3:]):
                w=A+B
                second+=det(w[::2])**2*det(w[1::2])**2*rest
        return first,second
    row=pair(tuple(point(d,i+1) for i in range(6)))
    same=pair((point(d,1),)*6)
    assert min(row)>0 and same[0]>0 and same[1]==0
    print("coefficient test with two equal-type groups, rank two",row,same)


def four():
    # All 18 occupied slots have the same type with p=q=2.
    # For Psi^6, the symmetric polarization is a positive constant
    # times the sum over pairings on twelve letters of the dot products.
    V=tuple(point(3,i+1) for i in range(3))
    @cache
    def pairings(a):
        if not a: return 1
        return sum(sum(x*y for x,y in zip(a[0],v))*pairings(a[1:i]+a[i+1:])
                   for i,v in enumerate(a[1:],1))
    A,B=Counter(),Counter()
    for v in product(V,repeat=6):
        exp=sum(w!=V[0] for w in v)
        A[exp]+=pairings(tuple(sorted(v+v)))
        B[exp]+=det(v[:3])**2*det(v[3:])**2
    def mul(P,Q):
        C=Counter()
        for i,x in P.items():
            for j,y in Q.items(): C[i+j]+=x*y
        return C
    for j in range(4):
        C={0:1}
        for i in range(3): C=mul(C,B if i<j else A)
        order=min(i for i,v in C.items() if v)
        assert order==4*j and C[order]>0
        print('four products, j',j,'order',order,'leading coefficient',C[order])


if __name__=="__main__":
    for args in ((3,2),(3,3),(4,3),(4,4)): sample(*args)
    independent()
    four()
