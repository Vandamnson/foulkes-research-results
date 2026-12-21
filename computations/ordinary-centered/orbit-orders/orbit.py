"""A balanced seven-slot product. Compute the orders from signed determinants."""
from collections import Counter
from itertools import combinations,permutations
from math import factorial,prod
assert __debug__

weights=((31,16,18,20,15,26,3),
         (25,27,5,53,22,23,56),
         (53,7,48,5,26,47,45),
         (26,16,25,10,12,26,4),
         (10,56,35,7,8,54,0))
slots=tuple(range(7))
choices=((2,5,6),(3,4),(1,5),(0,2,4),(3,6))


def determinant(I):
    # Specialize the independent variables to distinct odd integers.
    # Verify cancellation at this specialization by the full signed sum.
    coeff=Counter()
    minimum=None
    for p in permutations(I):
        z=sum(weights[i][v] for i,v in enumerate(p))
        if minimum is None or z<minimum:
            minimum=z
        inversions=sum(v>w for i,v in enumerate(p) for w in p[i+1:])
        term=prod(3+2*(7*i+v) for i,v in enumerate(p))
        coeff[z]+=(-1)**inversions*term
    assert coeff[minimum]!=0
    return minimum,coeff[minimum]


def image(p,sets):
    return tuple(tuple(sorted(p[i] for i in I)) for I in sets)


def evaluate():
    data={I:determinant(I) for k in range(2,6) for I in combinations(slots,k)}
    sets=choices+tuple(tuple(i for i in slots if i not in I) for I in choices)
    assert [sum(i in I for I in sets) for i in slots]==[5]*7
    def cost(S):
        return sum(data[I][0] for I in S)
    costs={p:cost(image(p,sets)) for p in permutations(slots)}
    assert len(costs)==factorial(7)
    seq=sorted(costs.values())
    assert seq[0]==386<seq[1]
    pi=min(costs,key=costs.get)
    fixed=image(pi,sets)
    # Re-center at identity and check the whole row again.
    assert all(cost(image(p,fixed))>seq[0] for p in costs if p!=slots)
    lead=prod(data[I][1] for I in fixed)
    assert lead
    return costs,seq,pi,lead,sets,len(data)


if __name__=="__main__":
    costs,seq,pi,lead,sets,count=evaluate()
    print("minors with expected leading term",count)
    print("orders",len(costs),"smallest, next, largest",seq[0],seq[1],seq[-1])
    print("unique minimizer",pi)
    print("leading coefficient at minimum",lead)
    print("least order of orbit determinant",factorial(7)*seq[0])
    print("heights",sorted(map(len,sets),reverse=True),"slot degree",5)
