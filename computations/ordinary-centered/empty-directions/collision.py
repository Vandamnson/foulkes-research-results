"""Expand (5) as one polynomial test, without choosing a list of directions."""
from itertools import combinations,product
from math import comb,prod
from assignments import basis,compact_rank,Counter,clean
from directions import parity
assert __debug__


def contraction(a,r,weight=None,prime=10009):
    h=len(r)+1
    d=[a-i for i in r]
    assert a%2==0 and min(d)>0
    if weight is None:
        weight=(h*a+sum(d))//2
    cols=[]
    for M in combinations(range(a+1),h):
        # s and every other variable use the monomial index = second exponent.
        exterior=Counter()
        for k,u in enumerate(M):
            rest=M[:k]+M[k+1:]
            for b in range(a+1):
                if b in rest: continue
                W=(b,)+rest
                exterior[u+a-b,tuple(sorted(W))]+=(-1)**(k+a-b)*comb(a,b)*parity(W)
        exterior=clean(exterior)
        for V in basis(d,weight-sum(M)):
            col=Counter()
            for bits in product((0,1),repeat=len(d)):
                z=prod(u if bit else D-u for D,u,bit in zip(d,V,bits))
                if not z: continue
                T=tuple(u-bit for u,bit in zip(V,bits))
                t=sum(bits)
                for (l,I),c in exterior.items():
                    col[l+t,I,T]+=c*z
            cols.append(clean(col))
    return weight,len(cols),compact_rank(cols,prime)


if __name__=='__main__':
    for a,r,w in [(4,(1,),None),(6,(2,),None),(6,(1,1),None),
                  (8,(2,1),None),(8,(1,1,1),13),(10,(2,1,1),14)]:
        assert a>2*sum(r)
        t,n,k=contraction(a,r,w)
        assert k==n>0
        print('a',a,'sizes',r,'weight',t,'columns',n,'rank modulo 10009',k,flush=True)
    for a in (4,6):
        r=(1,)*(a//2)
        t,n,k=contraction(a,r,prime=None)
        assert n-k==3
        print('at equality a',a,'sizes',r,'weight',t,'columns',n,'rank over Q',k,'nullity',n-k)
