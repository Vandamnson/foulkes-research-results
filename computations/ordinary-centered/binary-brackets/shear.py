"""Two linear brackets, a column of height two, one pair and a core contraction."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as tuples
from random import Random
from math import comb
from functools import cache
assert __debug__

rng=Random(78052)
A,B,Z,W=range(4)
basis=[tuple(int(i==j) for j in range(4)) for i in range(4)]


def add(*terms):
    return tuple(sum(c*b[i] for c,b in terms) for i in range(4))


def example():
    q={t:F(rng.randint(1,10)) for t in tuples(range(4),2)}
    f=[{t:F(rng.randint(-20,20)) for t in tuples(range(4),3)} for _ in range(2)]
    return q,f


def lift(data,s,shift=False,harm=False,raise_z=False,correction=True,adjust=True,contract=True):
    q,f=data
    def g(a,b):
        return s if a==b==B else q[tuple(sorted((a,b)))]
    @cache
    def ground(a,b):
        return sum(ai*bj*g(i,j) for i,ai in enumerate(a) if ai
                   for j,bj in enumerate(b) if bj)
    @cache
    def cub(h,u,v,w):
        val=sum(ai*bj*ck*f[h][tuple(sorted((i,j,k)))]
                for i,ai in enumerate(u) if ai for j,bj in enumerate(v) if bj
                for k,ck in enumerate(w) if ck)
        if harm:
            def p(a):
                return sum(t*((i+2)**(1+h)) for i,t in enumerate(a))
            val+=p(u)*ground(v,w)+p(v)*ground(u,w)+p(w)*ground(u,v)
        return val
    a,b,z,w=basis
    if raise_z: w=add((1,w),(3,z))
    if shift:
        z=add((1,z),(2,a),(-5,b))
        w=add((1,w),(3,a),(4,b))
    delta=g(A,A)*s-g(A,B)**2
    inv=((s/delta,-g(A,B)/delta),(-g(A,B)/delta,g(A,A)/delta))
    def orth(r):
        return add((1,r),*((-inv[i][j]*ground(t,r),u)
                   for i,u in enumerate((a,b)) for j,t in enumerate((a,b))))
    z,w=orth(z),orth(w)
    def block(u,v):
        def L(h,t,r,k,star):
            val=ground(t,t)*cub(h,t,r,k)-ground(r,k)*cub(h,t,t,t)/3
            if star and adjust:
                val-=ground(t,r)*cub(h,t,t,k)
            return val
        def mono(y1,y2):
            val=L(0,u,z,y1,False)*L(1,v,z,y2,False)
            if correction:
                val+=ground(z,z)*sum(inv[i][j]*L(0,u,m,y1,True)*L(1,v,n,y2,True)
                    for i,m in enumerate((a,b)) for j,n in enumerate((a,b)))
            return val
        return (mono(z,w)-mono(w,z))*delta**2
    if not contract:
        return block(add((1,a),(2,b)),add((2,a),(1,b)))
    # Antisymmetric pairing of cubics by four exact evaluations per direction.
    # Invert values at 0,1,-1,infinity for the coefficients in the second variable.
    def coeff(vals):
        u,p,m,v=vals
        return (u,(p-m)/2-v,(p+m)/2-u,v)
    args=(a,add((1,a),(1,b)),add((1,a),(-1,b)),b)
    cols=[coeff([block(u,v) for v in args]) for u in args]
    return sum((-1)**j*coeff([row[3-j] for row in cols])[j]/comb(3,j)
               for j in range(4))


def degree_at_most(vals,n):
    diffs=vals
    for _ in range(n+1):
        diffs=[b-a for a,b in zip(diffs,diffs[1:])]
    return not any(diffs)


if __name__=='__main__':
    for i in range(6):
        data=example()
        seq=[lift(data,F(j)) for j in range(-10,0)]
        # The site degree is eight, including Delta^2. A single varied ground
        # coordinate has at most that degree after all denominators cancel.
        assert degree_at_most(seq,8)
        assert seq[-1]!=0
        for op in ('shift','raise_z','harm'):
            assert lift(data,F(-1),**{op:True})==seq[-1]
        assert lift(data,F(-1),harm=True,adjust=False,contract=False)!=lift(data,F(-1),adjust=False,contract=False)
        assert lift(data,F(-1),harm=True,contract=False)==lift(data,F(-1),contract=False)
        assert degree_at_most([lift(data,F(j),contract=False) for j in range(-10,0)],8)
        omitted=[lift(data,F(j),correction=False,contract=False) for j in range(-10,0)]
        assert not degree_at_most(omitted,8)
    print("6 rational tests of the composed two-bracket operation")
    print("All invariant under shear, triangular change of Z, and translation by contractions")
    print("Before binary contraction, omitting (7) broke harmonicity and omitting (9) broke the degree test in all 6")
