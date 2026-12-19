"""Check the first-deletion distribution using explicit adjacent ratios."""
from collections import defaultdict
from fractions import Fraction as Q

from operators import content, corners, labels, shifts, strip_weights


def orders(t):
    if not any(t):
        yield ()
        return
    for i,c in enumerate(t):
        if c:
            u = t[:i]+(c-1,)+t[i+1:]
            for seq in orders(u):
                yield (i,)+seq


def path_probabilities(lam, nu):
    # A product with the adjacent squared-coordinate ratios. Each pair of
    # different rows uses the actual two box contents, independent of order.
    t = tuple(x-y for x,y in zip(lam, nu))
    by_row = defaultdict(Q)
    count = 0
    for order in orders(t):
        box = [lam[j]-j-order[:k].count(j) for k,j in enumerate(order)]
        weight = Q(1)
        for k, row in enumerate(order):
            for j in range(k):
                if order[j] != row:
                    d = box[j]-box[k]
                    assert abs(d) >= 2
                    weight *= Q(d+1,d)
        by_row[order[0]] += weight
        count += 1
    mass = sum(by_row.values())
    return count, tuple(by_row[i]/mass for i in range(len(lam)))


def check(a,b,lam):
    assert len(lam)==a and sum(lam)==a*b
    q = corners(lam)
    x = shifts(lam)
    assert sum(q)==a and sum(s*t for s,t in zip(x,q))==a*b
    first = next(i for i in range(a) if q[i])
    stats = [0,0,0]
    for nu in labels(lam):
        n,p = path_probabilities(lam,nu)
        w = strip_weights(lam,nu)
        assert tuple(a*u for u in p)==w
        A = content(lam)-content(nu)+a*(3*a-1)//2
        assert A==sum(s*t for s,t in zip(x,w))
        stats[0] += 1
        stats[1] += n
        stats[2] += int(nu[-1]<0)
        for i in range(a):
            covered = (lam[-1]>=a-1 or (lam[-1]==a-2 and i<a-1)
                       or (lam[-1]==a-3 and i==first))
            if covered and nu[-1]<0 and w[i] and q[i]*x[i]:
                assert A < (a-2)*b+2*x[i]
    print(a,b,lam,*stats)


if __name__ == '__main__':
    print('a b shape labels paths extra-labels')
    for args in [(3,5,(9,4,2)),(4,5,(12,6,2,0)),(4,5,(9,5,4,2)),
                 (5,6,(10,7,5,4,4)),(5,6,(10,10,5,3,2)),(6,7,(11,10,8,6,4,3)),
                 (6,8,(12,10,9,6,6,5)),(6,8,(12,9,8,7,6,6))]:
        check(*args)
