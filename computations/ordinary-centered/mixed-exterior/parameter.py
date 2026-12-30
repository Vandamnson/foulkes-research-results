"""Local coefficient checks of Sections 5-7.

The first sign uses labelled exterior factors in letter order. The second
uses exterior multiplication of the omitted blocks. These tests concern
the insertion formulas, not global plethysm multiplicities.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import factorial, prod
from random import Random

assert __debug__


def sign(data):
    return (-1)**sum(x>y for i,x in enumerate(data) for y in data[i+1:])


def placements(q,blocks):
    cs=[len(c) for c in blocks]
    return factorial(q)//(factorial(q-sum(cs))*prod(factorial(d) for d in cs))


def polarization(q,blocks,words,old):
    # Distribute the primary word over the satellite positions.
    # All secondary replacements go to the first position.
    w=len(blocks)
    dest={x:i for i,c in enumerate(words) for x in c}
    assert set(dest)==set(blocks[0])
    raw=[]
    for x in range(q):
        for i,c in enumerate(blocks):
            if x in c:
                raw.append((w+dest.get(x,0),x))
            else:
                raw.append((i,x))
    for i,c in enumerate(old):
        raw.extend((w+i,x) for x in c)
    if len(set(raw))!=len(raw):
        return 0
    # The symmetric average assigns these exact letter sets with
    # probability multiplicity/q!. Include (5).
    multiplicity=factorial(q-sum(map(len,blocks)))*prod(factorial(len(c)) for c in blocks)
    coeff=Fraction(placements(q,blocks)*multiplicity,factorial(q))
    assert coeff==1
    return sign(raw)


def signed_wedge(q,blocks,words,old):
    w=len(blocks)
    # Transpose the rectangular array of slots, then take complements.
    e=(q*(q-1)//2)*(w*(w-1)//2)
    e+=len(blocks[0])*(w-1)*q
    val=(-1)**e
    for c in blocks:
        val*=sign([x for x in range(q) if x not in c]+list(c))
    # The secondary blocks have even length. Move them through the
    # other words and markers in their entirety.
    omitted=sum(blocks[1:],())
    if set(omitted)&set(old[0]):
        return 0
    val*=sign(omitted+old[0])
    # This residual sign can depend on the output reading.
    rem=[(0,x) for x in sorted(omitted+old[0])]
    rem+=[(i,x) for i,c in enumerate(old[1:],1) for x in c]
    assignment={x:i for i,c in enumerate(words) for x in c}
    return val*sign([(assignment[x],x) for x in blocks[0]]+rem)


def compare():
    rng=Random(107032)
    count=zero=0
    for q in range(9,23):
        for w in range(1,min(5,(q-3)//2)+1):
            for D in range(3,min(8,q-2*(w-1))+1):
                for _ in range(45):
                    letters=rng.sample(range(q),q)
                    primary=tuple(sorted(letters[:D]))
                    n=rng.randint(2,min(D,4))
                    cuts=[0]+sorted(rng.sample(range(1,D),n-1))+[D]
                    words=[tuple(sorted(letters[i:j])) for i,j in zip(cuts,cuts[1:])]
                    blocks=[primary]
                    k=D
                    for i in range(1,w):
                        d=2*rng.randint(1,(q-k)//2-(w-1-i))
                        blocks.append(tuple(sorted(letters[k:k+d])))
                        k+=d
                    old=[tuple(sorted(rng.sample(letters[D:],rng.randint(0,min(q-D,2)))))
                         for _ in range(n)]
                    actual=polarization(q,blocks,words,old)
                    assert actual==signed_wedge(q,blocks,words,old)
                    count+=1
                    zero+=int(actual==0)
    print("Labelled placements",count,"including vanishing overlaps",zero)


def coefficient_expansion():
    """Enumerate all placements for short tuples and collect ordered powers.

    Compare coefficients in the commuting variables for the secondary cores.
    Include multiplicities from repeated sizes and collisions with the old
    monomial, and varying powers of the parameter on the inputs.
    """
    count=collisions=ties=0
    for q in range(7,11):
        D=2
        old=[(q-1,),()]
        primary=(0,2)
        words=[(0,),(2,)]
        pool=tuple(x for x in range(q) if x not in primary)
        subsets={d:list(combinations(pool,d)) for d in range(2,len(pool)+1,2)}
        for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(3,0)):
            w=1+i+j
            A=defaultdict(int)
            B=defaultdict(int)
            for d in product(subsets,repeat=w-1):
                if sum(d)>q-D or any(v%4!=(2 if k<i else 0) for k,v in enumerate(d)):
                    continue
                seen=0
                for C in product(*(subsets[x] for x in d)):
                    if len(set(sum(C,())))!=sum(d):
                        continue
                    seen+=1
                    blocks=[primary]+list(C)
                    for oldvar in ((),(pool[:2],),(pool[:2],pool[-2:])):
                        b=sum(map(len,oldvar))
                        r=b+2
                        out=tuple(sorted(oldvar+C))
                        row=tuple(sorted(sum(C,())+old[0]))
                        key=(out,row,r+sum(d))
                        assert key[2]-sum(map(len,out))==2
                        A[key]+=polarization(q,blocks,words,old)
                        B[key]+=signed_wedge(q,blocks,words,old)
                        count+=1
                        collisions+=bool(set(oldvar)&set(C))
                        ties+=int(len(set(d))<len(d))
                        for loss in range(1,q-D-sum(d)+1):
                            # Any uncapped term loses this many extra letters.
                            assert r+sum(d)-(b+sum(d)+loss)<r-b
                assert seen==placements(q-D,[range(t) for t in d])
            assert dict(A)==dict(B)
    print("Ordered terms",count,"old/new collisions",collisions,"equal sizes",ties)


def probe():
    rng=Random(1732)
    cases=0
    for _ in range(1500):
        U=rng.randint(3,10)
        n=rng.randint(3,11)
        base=n+1
        a=[0]*(n-1)
        for _ in range(rng.randrange(U)):
            a[rng.randrange(n-1)]+=1
        c=[base**x for x in a]
        for anchor in range(n):
            v=c[:]
            v.insert(anchor,-sum(c))
            tests=[v[r]**2*base**(2*max(-d,0))-v[0]**2*base**(2*max(d,0))
                   for r in (1,2) for d in range(1-U,U)]
            assert (0 not in tests)==(anchor==0)
            assert len(tests)+sum(a)<=5*U
            cases+=1
    print("Anchor tests",cases)


if __name__=='__main__':
    compare()
    coefficient_expansion()
    probe()
