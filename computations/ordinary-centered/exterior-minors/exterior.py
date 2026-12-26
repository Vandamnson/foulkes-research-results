"""Compare signed odd derivations with all contraction minors on sample words."""
from collections import Counter
from itertools import combinations, product
from math import factorial
from random import Random


def sign(seq):
    return (-1)**sum(x > y for x,y in combinations(seq,2))


def direct(sites,m,q,r=0):
    # Apply B^Y in increasing order, retaining the first (added) factor.
    if r == q:
        if len(sites[0]) != m+2: return Counter()
        rest = sites[1:]
        if len(set(rest)) != m+2: return Counter()
        return Counter({(sites[0],tuple(sorted(rest))):sign(rest)})
    result = Counter()
    for j,A in enumerate(sites):
        degree = len(A)-m+1
        if r not in A or not degree or (j==0 and degree==3): continue
        loc = A.index(r)
        c = degree*(-1)**(sum(len(B)-m for B in sites[:j])+loc)
        new = sites[:j]+(A[:loc]+A[loc+1:],)+sites[j+1:]
        for key,v in direct(new,m,q,r+1).items(): result[key] += c*v
    return result


def minors(w,m):
    # Assign one removed index to each labeled variable and antisymmetrize
    # both index lists. Repeated variables count as distinct choices.
    result = Counter()
    for ix in product(range(m),repeat=m+2):
        J = tuple(A[j] for A,j in zip(w,ix))
        if len(set(J)) != m+2: continue
        I = tuple(A[:j]+A[j+1:] for A,j in zip(w,ix))
        if len(set(I)) != m+2: continue
        result[tuple(sorted(J)),tuple(sorted(I))] += (-1)**sum(ix)*sign(J)*sign(I)
    return result


def check(m,q,trials):
    rng = Random(m*100+q)
    U = tuple(range(q))
    low = list(combinations(U,m))
    signs = {}
    count = 0
    for _ in range(trials):
        w = tuple(rng.choices(low,k=m+2))
        actual,expected = direct((U,)+w,m,q),minors(w,m)
        factor = factorial(q-m+1)//6
        for key in set(actual)|set(expected):
            assert abs(actual[key]) == factor*abs(expected[key])
            if actual[key]:
                J,I = key
                s = actual[key]//(factor*expected[key])
                assert s == signs.setdefault(J,s)
                count += 1
    assert count > 0
    print("m q",m,q,"words",trials,"nonzero coefficients",count,
          "distinct row sets",len(signs),"signs",sorted(set(signs.values())))


if __name__ == "__main__":
    for m,n in [(2,300),(3,120),(4,40),(5,4)]:
        for q in (m+3,m+5): check(m,q,n)
