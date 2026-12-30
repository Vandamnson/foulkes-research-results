"""Averaged intertwiners between site spaces, with traces and the fixed directions."""
from generators import Poly, variables
from coordinates import cumulants
from itertools import combinations


def order_cost(f,n):
    return f.degree()-2*cumulants(f,n).degree()


def check(a,b):
    old = variables(a)
    x = variables(b)
    v = [a*i-sum(old) for i in old]
    h = [b*i-sum(x) for i in x]
    U = sum(i**2 for i in v)
    V = sum(i**3 for i in v)
    P = a*(a+1)*sum(i**4 for i in v)-3*(a-1)*U**2
    count = strict = increased_cap = 0
    for f in [Poly(1),U,V,P,P+U**2,U*V,U**3]:
        if not f:
            continue
        cost = order_cost(f,a)
        r = f
        for s in range(2):
            if not r:
                break
            for e in range(3):
                # The averaged operator includes the smaller centered tensor
                # and inserts e copies of the first extra vertex.
                g = Poly()
                for I in combinations(range(b),a):
                    g += r.sub([x[i] for i in I])*sum(h[j]**e for j in range(b) if j not in I)
                if not g:
                    continue
                target_cost = order_cost(g,b)
                assert target_cost >= cost
                if s == e == 0:
                    assert target_cost == cost
                count += 1
                strict += int(target_cost > cost)
                increased_cap += int(max(m.count(0) for m in g)>max(m.count(0) for m in f))
            r = sum(r.diff(i).diff(i) for i in range(a))
    print('sites',a,b,'nonzero tests',count,'strict increases',strict,'raised cap',increased_cap)


def restrictions():
    for a,b in [(2,3),(3,4),(3,5),(4,5),(4,6)]:
        check(a,b)


if __name__ == '__main__':
    restrictions()
