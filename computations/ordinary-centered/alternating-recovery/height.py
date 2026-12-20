"""The two averaged maps. Coordinates store sums of coefficients on slot orbits."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial,prod
from operators import powers,weight,parity,sub,add,clean,steps
from functools import cache
from fractions import Fraction

assert __debug__


@cache
def actC(N,h):
    a=len(N)
    v=Counter()
    es=powers(h,1)
    for T in combinations(range(a),h):
        for seq in permutations(es):
            t=prod(N[i][e.index(1)] for i,e in zip(T,seq))
            if not t:
                continue
            for y in permutations(es):
                O=list(N)
                for i,x,e in zip(T,seq,y):
                    O[i]=add(sub(N[i],x),e)
                v[tuple(sorted(O))]+=parity(seq)*parity(y)*t
    return clean(v)

@cache
def next0(A):
    v=Counter()
    for z in product(*(steps(p,1) for p in A)):
        u,r,w=zip(*z)
        v[weight(u),tuple(sorted(r))]+=prod(w)
    return v

def both(A,g):
    # Acting on one ordered representative, then averaging all slots, gives
    # the same answer as starting with its normalized donor orbit average.
    v={((),A):1}
    for i in range(g):
        y=Counter()
        for (U,T),f in v.items():
            for (u,N),w in next0(T).items():
                y[tuple(sorted(U+(u,))),N]+=w*f
        v=y
    s=Counter();t=Counter()
    h=len(A[0])
    for (U,T),f in v.items():
        s[tuple(sorted(U+T))]+=f
        for N,w in actC(T,h).items():
            t[tuple(sorted(U+N))]+=f*w
    return s,t
@cache
def norm(T):
    # The squared norm of an orbit average, multiplied by b!.
    return prod(factorial(i) for t in T for i in t)*prod(factorial(i) for i in Counter(T).values())
def pair(v,w):
    return sum(x*norm(t)*w[t] for t,x in v.items())


def alternate(A,g):
    # Differentiate the determinant times the exterior monomial first,
    # then compare with differentiating only the alternating part.
    from matchings import all_matchings,ordinary
    a=len(A)
    full=Counter(); bare=Counter()
    for p in permutations(powers(a,1)):
        row=tuple(map(add,A,p))
        for word,w in ordinary(row,a,g,()).items():
            full[tuple(sorted(word))]+=parity(p)*w
    # For (8) use one ordered input. Alternating A changes the sign of
    # the determinant at the same time, so every ordering gives the same sum.
    for M in all_matchings(a,g):
        for word,w in ordinary(A,a,g,M).items():
            for p in permutations(powers(a,1)):
                row=tuple(map(add,word[g:],p))
                bare[tuple(sorted(word[:g]+row))]+=w*parity(p)
    assert clean(full)==clean(bare) and clean(full)


def test(a,g,wt):
    from itertools import combinations_with_replacement
    cols=[]
    for A in combinations_with_replacement(powers(a,a+g),a):
        if weight(A)==wt:
            d,b=both(A,g)
            cols.append((d,b))
    assert cols and any(clean(y) for x,y in cols)
    assert all(pair(x,t)==pair(z,y) for x,y in cols for z,t in cols)
    print("full height operator",a,g,"weight",wt,"columns",len(cols),"symmetric pairing",flush=True)


def binary():
    A=((0,5),(2,3),(3,2),(5,0))
    M=((0,5),(0,5),(5,0),(5,0))
    d,b=both(A,1)
    x,y=both(M,1)
    # Independent pass on labeled binary monomials with no use of orbit
    # compression during the differentiations.
    from matchings import ordinary
    def raw(N):
        D=ordinary(N,4,1,())
        plain=Counter()
        minor=Counter()
        for row,w in D.items():
            plain[tuple(sorted(row))]+=w
            for i,j in combinations(range(1,5),2):
                for r,s in [(0,1),(1,0)]:
                    c=w*row[i][r]*row[j][s]
                    if c:
                        minor[tuple(sorted(row))]+=c
                        z=[list(t) for t in row]
                        z[i][r]-=1; z[i][s]+=1
                        z[j][s]-=1; z[j][r]+=1
                        minor[tuple(sorted(map(tuple,z)))]-=c
        return clean(plain),clean(minor)
    assert raw(A)==(clean(d),clean(b))
    assert raw(M)==(clean(x),clean(y))
    left=Fraction(pair(x,b),factorial(5))
    right=Fraction(pair(d,y),factorial(5))
    print("binary pairing with four donors",left,right)
    assert (left,right)==(-2764800000,-11059200000)


if __name__=="__main__":
    for A,g in [(((0,3),(2,1)),2),
                (((0,0,4),(1,2,1),(3,1,0)),2),
                (((0,1,4),(1,3,1),(4,1,0)),3)]:
        alternate(A,g)
        print("determinant expansion verified",A,g,flush=True)
    for args in [(3,1,(4,4,4)),(3,2,(6,5,4)),(4,1,(13,3,2,2))]:
        test(*args)
    binary()
