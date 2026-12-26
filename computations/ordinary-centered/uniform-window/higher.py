"""Harmonic corrections of higher even entries at a pure-power empty evaluation."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product


def odd(x):
    return x[0].bit_count()%2


def put(out,key,val):
    out[key] += val
    if not out[key]:
        del out[key]


def insert(term,t):
    if t[0]==0:
        return int(t[1]==0),term
    if odd(t) and t in term:
        return 0,term
    sign = (-1)**(odd(t)*sum(odd(v) for v in term if v<t))
    return sign,tuple(sorted((t,)+term))


def B(poly,s,i,c):
    out = defaultdict(Q)
    for term,n in poly.items():
        left = 0
        for index,(mask,h) in enumerate(term):
            if mask&(1<<i):
                mult = h if c else s+mask.bit_count()-h
                if mult:
                    sign = (-1)**(left+(mask% (1<<i)).bit_count())
                    before = term[:index]
                    p,key = insert(term[index+1:],(mask^(1<<i),h-c))
                    if p:
                        for x in reversed(before):
                            d,key = insert(key,x)
                            p *= d
                            if not p:
                                break
                        if p:
                            put(out,key,sign*p*mult*n)
            left += mask.bit_count()%2
    return out


def harmonic(s,k,h):
    key = (((1<<k)-1,h),)
    poly = {key:Q(1)}
    for i in range(k):
        tail = defaultdict(Q,poly)
        for c in (0,1):
            # At z=X we take p(X^s)=1 and the other empty entries zero.
            scalar = Q(1) if c else Q(1,s+1)
            for t,n in B(poly,s,i,c).items():
                sign,new = insert(t,(1<<i,c))
                if sign:
                    put(tail,new,-sign*n*scalar)
        poly = tail
    assert poly[key]==1
    for term in poly:
        if term!=key:
            assert any(mask.bit_count()==1 and j<=1 for mask,j in term)
    for i,c in product(range(k),range(2)):
        assert not B(poly,s,i,c)
    return len(poly)


if __name__ == "__main__":
    for k in (2,4,6):
        for s in (2,5,11):
            sizes = [harmonic(s,k,h) for h in range(s+k+1)]
            print("row degree",k,"shift",s,"entries",len(sizes),
                  "largest expansion",max(sizes),"all contractions zero")
