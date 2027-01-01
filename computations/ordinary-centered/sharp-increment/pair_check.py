"""Independent small checks of Pair.md. Python standard library."""
from collections import Counter
from functools import lru_cache


def shapes(p, cap=None):
    if not p:
        yield ()
        return
    cap = p if cap is None else min(cap, p)
    for d in range(cap, 0, -1):
        for rest in shapes(p-d, d):
            yield (d,) + rest


def boxes(shape, skew=False):
    return tuple((i,j) for i,d in enumerate(shape)
                 for j in range(2 if skew and i == 0 else 0, d))


@lru_cache(None)
def standard(cells):
    if not cells:
        return ((),)
    last = [p for p in cells if (p[0]+1,p[1]) not in cells
            and (p[0],p[1]+1) not in cells]
    return tuple(t+(p,) for p in last
                 for t in standard(tuple(c for c in cells if c != p)))


def maj(t):
    return sum(i for i in range(1,len(t)) if t[i][0] > t[i-1][0])


def interlaces(nu, eta):
    if len(eta) > len(nu):
        return False
    w = eta + (0,) * (len(nu) - len(eta))
    return all(a >= b >= c for a, b, c in zip(nu,w,nu[1:]+(0,)))


def check_tableaux():
    n = classes = 0
    for p in range(2,13):
        candidates = tuple(shapes(p-2))
        for nu in shapes(p):
            if nu[0] < 2:
                continue
            source = standard(boxes(nu))
            target = standard(boxes(nu,True))
            lookup = set(target)
            assert len(source) <= (p-1)*len(target)

            for t in source:
                j = t.index((0,1))
                u = t[1:j]+t[j+1:]
                assert j > 0 and u in lookup
                assert maj(u) <= maj(t) + p
                assert ((0,0),)+u[:j-1]+((0,1),)+u[j-1:] == t
                n += 1
            rhs = Counter(maj(t) for eta in candidates if interlaces(nu,eta)
                          for t in standard(boxes(eta)))
            assert rhs == Counter(maj(t) for t in target)
            classes += 1
    print("horizontal deletions through size 12", n)
    print("skew Pieri major-index polynomials", classes)


def check_semistandard():
    budget = 9
    classes = 0
    for p in range(2,10):
        for nu in shapes(p):
            if nu[0] < 2:
                continue
            diagram = boxes(nu,True)
            values, counts = {}, Counter()

            def visit(position,total):
                if position == len(diagram):
                    counts[total] += 1
                    return
                i,j = diagram[position]
                lower = max(values.get((i,j-1),0), values.get((i-1,j),-1)+1)
                for value in range(lower,budget-total+1):
                    values[i,j] = value
                    visit(position+1,total+value)

            visit(0,0)
            pred = Counter(maj(t) for t in standard(diagram))
            for d in range(1,p-1):
                for j in range(d,budget+1):
                    pred[j] += pred[j-d]
            assert all(counts[i] == pred[i] for i in range(budget+1))
            classes += 1
    print("skew semistandard counts through weight 9",classes)


if __name__ == "__main__":
    assert __debug__
    check_tableaux()
    check_semistandard()
