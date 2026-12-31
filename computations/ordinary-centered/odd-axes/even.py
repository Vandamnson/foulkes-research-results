"""Independent checks of scalar cancellation and translation in Even-gap.md."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb


def scalar(g, m):
    # For j nonfinal exchanges there are binom(g-1,j) m^j choices.
    terms = []
    value = Q(1)
    for j in range(g):
        if j:
            value /= -m*g
        for last in (0,1):
            count = comb(g-1,j)*m**j*(m-1)**last
            terms.append((-1)**(j+last)*count*g**j*value)
    return sum(terms)


def expand(translate):
    # Coordinates represent coefficients of A, B, t. Compute the wedge
    # of the squares in each of the three summands of the local operator.
    A, B = (1,0,translate), (0,1,translate)
    neg = lambda v: tuple(-x for x in v)
    sub = lambda u,v: tuple(x-y for x,y in zip(u,v))
    terms = [(1,A,B),(Q(1,2),neg(A),sub(B,A)),(Q(1,2),sub(A,B),neg(B))]
    out = defaultdict(int)
    for c,u,v in terms:
        for i,j,k,l in product(range(3),repeat=4):
            indices = (i,j,k,l)
            if tuple(indices.count(x) for x in range(3)) != (1,2,1):
                continue
            x,y = [''.join(sorted('ABt'[a] for a in pair))
                   for pair in ((i,j),(k,l))]
            if x == y:
                continue
            sign = 1 if x < y else -1
            out[tuple(sorted([x,y]))] += sign*c*u[i]*u[j]*v[k]*v[l]
    return {key:value for key,value in out.items() if value}


if __name__ == '__main__':
    count = 0
    for g in range(4,33,2):
        for delta in range(1,g):
            assert max(2*(delta+1),3)<(g+1)*delta
        for m in range(2,13):
            assert scalar(g,m) == 2**(g-1)*(2-m)
            count += 1
    assert not expand(0)
    assert expand(1) == {('At','BB'):3, ('AB','Bt'):-2}
    print('Even gaps checked for pole orders', list(range(4,33,2)))
    print('Signed scalar sums checked',count)
    print('Coefficient before translation', expand(0))
    for (left,right),value in sorted(expand(1).items()):
        print('Translated coefficient',value,left,'wedge',right)
