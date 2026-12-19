"""Direct tests of the simultaneous double specialization and the swap identity."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from random import Random


def linear(a,x):
    return sum(t*u for t,u in zip(a,x))


def plus(u,v):
    return tuple(x+y for x,y in zip(u,v))


def permanental(rows):
    # Dynamic programming over used columns, also for repeated rows.
    partial={0:1}
    for row in rows:
        new={}
        for mask,weight in partial.items():
            for j,coefficient in enumerate(row):
                bit=1<<j
                if not mask&bit and coefficient:
                    new[mask|bit]=new.get(mask|bit,0)+coefficient*weight
        partial=new
    return partial.get((1<<len(rows))-1,0)


def polar(letters,donor,tail):
    """Donor polarization of a product of minors [donor, tail_j]."""
    rows=[]
    for k,(u,v) in enumerate(letters):
        if k<len(tail):
            y=tail[k]
            row=tuple(linear(u,x)*linear(v,y)-linear(v,x)*linear(u,y) for x in donor)
        else:
            row=tuple(linear(u,x) for x in donor)
        rows.append(row)
    return F(permanental(rows),factorial(len(donor)))


def check():
    rng=Random(5071)
    def vector():
        return tuple(rng.randint(-4,4) for _ in range(4))
    stats=nonzero=0
    for n,p,repetitions in [(2,2,16),(3,5,8),(4,4,8),(4,6,6),(5,6,2),(6,7,2)]:
        for _ in range(repetitions):
            letters=tuple((vector(),vector()) for _ in range(p))
            x=vector()
            ys=tuple(vector() for _ in range(n))
            for k in range(n+1):
                for subset in combinations(range(n),k):
                    # Evaluate the donor-symmetrized left side at diagonal x.
                    donor=tuple(ys[j] for j in subset)+(x,)*(p-k)
                    tail=tuple(x if i in subset else y for i,y in enumerate(ys))
                    left=polar(letters,donor,tail)
                    value=0
                    for terms in permutations(subset):
                        z=list(ys)
                        for i,j in zip(subset,terms):
                            z[i]=ys[j]
                        value+=prod(linear(u,x)*linear(v,z[i])-linear(v,x)*linear(u,z[i])
                                    if i<n else linear(u,x) for i,(u,v) in enumerate(letters))
                    right=F((-1)**k*value,comb(p,k)*factorial(k))
                    assert left==right,(n,p,subset,left,right)
                    stats+=1
                    nonzero+=bool(left)
    print("individual swap identities",stats,"nonzero",nonzero)

    # Evaluate triples independently using their three directions,
    # then compare to the expansion of all disjoint antisymmetrizers.
    steps=seen=0
    for b,p,repetitions in [(1,3,10),(2,5,8),(3,6,4)]:
        for _ in range(repetitions):
            x=vector()
            ys=[vector() for _ in range(b)]
            # Use identical linear forms in each pair for symmetry.
            letters=tuple(e for _ in range(b) for e in [(vector(),vector())]*2)
            letters+=tuple((vector(),vector()) for _ in range(p-2*b))
            triple=swaps=0
            for choices in product(range(3),repeat=b):
                donor=[x]*(p-2*b)
                tail=[]
                for y,j in zip(ys,choices):
                    directions=[x,y,plus(x,y)]
                    tail.extend([directions.pop(j)]*2)
                    donor.extend(directions)
                triple+=(-1)**choices.count(2)*polar(letters,donor,tail)
            for terms in product((0,1),repeat=2*b):
                tail=[y for y in ys for _ in range(2)]
                donor=[x]*p
                for i,t in enumerate(terms):
                    if t:
                        donor[i],tail[i]=tail[i],donor[i]
                swaps+=(-1)**sum(terms)*polar(letters,donor,tail)
            assert swaps==triple
            steps+=1
            seen+=bool(swaps)
    print("triple evaluations",steps,"nonzero",seen)


if __name__=="__main__":
    check()
