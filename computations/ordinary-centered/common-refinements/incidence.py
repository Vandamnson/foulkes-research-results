"""Check the marked recovery and the smaller reversed transfer on labeled sets."""
from itertools import combinations, product
from math import factorial, prod

assert __debug__


def partitions(labels, k):
    if not labels:
        yield ()
        return
    first,*others = labels
    for z in combinations(others,k-1):
        piece = frozenset([first,*z])
        for rest in partitions([t for t in others if t not in piece],k):
            yield (piece,)+rest


def refine(row, endpoint):
    return all(any(p<=b for b in endpoint) for p in row)


def all_parts(B):
    if not B:
        yield ()
        return
    first,*others = sorted(B)
    for size in range(len(B)):
        for z in combinations(others,size):
            block = frozenset((first,)+z)
            for rest in all_parts(B-block):
                yield (block,)+rest


def elementary(B):
    for row in all_parts(B):
        yield row, prod((-1)**(len(t)-1)*factorial(len(t)-1) for t in row)


def runs(a, b):
    return tuple(frozenset(range(j*a,(j+1)*a)) for j in range(b))


def marked(a,b):
    # Test all potentially nonzero entries of one marked row. P is
    # indivisible, so use a tokens of weight a and the remaining singles.
    y = runs(a,b)
    P,Q = y[:a],y[a:]
    atoms = P+tuple(frozenset([j]) for j in range(a*a,a*b))

    def distribute(A):
        if not A:
            yield ()
            return
        head,*others = A
        for k in range(min(len(others),b-len(head))+1):
            for group in combinations(others,k):
                part = head.union(*group)
                if len(part)==b:
                    for rest in distribute([p for p in others if p not in group]):
                        yield (part,)+rest

    rows = [(P+sum((p for p,c in group),()),prod(c for p,c in group))
            for group in product(*(elementary(B) for B in Q))]
    assert all(refine(row,y) for row,c in rows)
    good = set()
    count = hits = 0
    for x in distribute(atoms):
        assert len(x)==a
        count += 1
        value = int(all(len(B&A)==1 for A in x for B in Q))
        total = 0
        for row,c in rows:
            if refine(row,x):
                good.add(row)
                total += c
        assert total == value
        hits += value
    assert hits == factorial(a)**(b-a)
    print("marked", (a,b), count, hits, len(good), len(rows))


def leading(a,b):
    h,r = divmod(b,a)
    x = runs(b,a)
    q = list(range(a*b))
    # The sum over all choices of retained whole blocks in a table is
    # nonzero only when there are ah actual whole intersections.
    P = tuple(frozenset(range(i*b+j*a,i*b+(j+1)*a))
              for i in range(a) for j in range(h))
    remaining = [i for i in q if not any(i in B for B in P)]
    residual_input = tuple(B.intersection(remaining) for B in x)
    actual = 0
    for rest in partitions(remaining,a):
        y=P+rest
        small = prod(factorial(len(A&B)) for A in residual_input for B in rest)
        # Count residual refinements with their number of cyclic orders.
        large = 0
        for pieces in product(*(all_parts(B) for B in rest)):
            row = P+sum(pieces,())
            if refine(row,x):
                assert refine(row,y)
                assert sum(len(B)==a for B in row)==a*h
                large += prod(factorial(len(B)-1) for B in row if len(B)<a)
        assert large == small
        actual += 1
    assert actual==factorial(a*r)//(factorial(a)**r*factorial(r))
    print("remainder", (a,b), r, actual)


if __name__=="__main__":
    print("marked (a,b)  compatible inputs  marked nonzeros  common rows  rows")
    for pair in [(2,3),(2,4),(2,5),(3,3),(3,4),(3,5),(4,5)]:
        marked(*pair)
    print("remainder (a,b) r  residual outputs for fixed whole blocks")
    for pair in [(2,4),(3,4),(3,5),(3,8),(4,6),(4,10)]:
        leading(*pair)
