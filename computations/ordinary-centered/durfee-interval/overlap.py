"""Three factors in the regular representation. Keep the order until overlaps cancel."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"power-interval"))
from boolean import op, exp, subsets, add, mul
assert __debug__


def check(r,s):
    n=r+s
    A=frozenset(range(n))
    B=frozenset(range(r))
    sets=list(subsets(A))
    def roots(C,inv):
        return {(((j,),()) if i==0 else ((),(j,))):
                (-1 if not inv else (-1)**j)*sum(Q(1,x**j) for x in centers)/j
                for i,centers in enumerate(C)
                for j in range(1,(r,s)[i]+1)}
    R=roots(((7,7),(11,)),False)
    J=roots(((8,13),(9,9)),True)
    G={((1,),()):Q(1),((),(1,)):Q(1),((2,),()):Q(-1,41),
       ((1,1),()):Q(2,71),((1,),(1,)):Q(-1,53),((2,),(1,)):Q(1,231),
       ((1,),(2,)):Q(-1,123),((3,),()):Q(-1,1531), ((),(2,)):Q(2,61)}
    def family(g):
        f=exp(g,r,s)
        return {I:op(n,I&B,I-B,f) for I in sets}
    W,Y,S=map(family,(R,J,G))
    target=family(add([(1,R),(1,J),(1,G)]))[A]
    # Direct disjoint supports, before dividing by the full site factor.
    direct=add((1,mul(mul(W[I],Y[L]),S[A-I-L]))
               for I in sets for L in subsets(A-I))
    assert direct==target
    def upper(F):
        return {H:add((1,F[I]) for I in sets if H<=I) for H in sets}
    P,Qop=map(upper,(W,Y))
    empty=frozenset()
    K={H:add(((-1)**(len(H)-len(L)),S[A-L]) for L in subsets(H))
       for H in sets}
    assert any(mul(P[I],Qop[L])!=mul(Qop[L],P[I]) for I,L in product(sets,repeat=2))
    pairs={(I,L):mul(P[I],Qop[L]) for I,L in product(sets,repeat=2)}
    def terms(H,overlap=True):
        return mul(add(((-1)**len(E),pairs[I|E,(H-I)|E])
                       for I in subsets(H) for E in (sets if overlap else (empty,))),K[H])
    assert target==add((1,terms(H)) for H in sets)
    assert target!=add((1,terms(H,False)) for H in sets)
    assert target!=terms(empty)
    print("sizes",r,s,"coefficients",len(target),"ordered pairs",len(pairs),
          "overlap and site corrections both necessary")


if __name__=="__main__":
    for sizes in ((3,0),(3,1),(4,0),(3,2)):
        check(*sizes)
