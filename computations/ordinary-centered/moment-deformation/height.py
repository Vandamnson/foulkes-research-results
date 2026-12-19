"""Expand the marked determinants independently of the orbit recursion."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations
from math import prod, lcm
from layers import distinct, initial, leading, lists, reduce_row, small


def expand(n,h,a):
    # Series W with the requested cap. Use Newton recurrence for E.
    m = n-h
    E = [{():Q(1)}]
    for j in range(1,m+1):
        c = defaultdict(Q)
        for s in range(2,min(j,a)+1):
            q = (s,)+(0,)*(h-1)
            for p,k in E[j-s].items():
                c[tuple(sorted(p+(q,)))] += (-1)**(s-1)*k/j
        E.append(c)
    out = defaultdict(Q)
    for sigma in permutations(range(h)):
        sign = (-1)**sum(x>y for i,x in enumerate(sigma) for y in sigma[i+1:])

        def term(i, degree, factors):
            if i==h:
                for p,c in E[m-degree].items():
                    out[tuple(sorted(p+factors))] += sign*(-1)**degree*c
                return
            for d in range(min(m-degree,a-2)+1):
                u = [d]+[0]*(h-1)
                u[i] += 1
                u[sigma[i]] += 1
                term(i+1,degree+d,factors+(tuple(u),))

        term(0,0,())
    return {p:c for p,c in out.items() if c}


def check_highest(w, wt):
    assert w
    h = len(wt)
    for word in w:
        assert tuple(map(sum,zip(*word)))==wt
    for j in range(1,h):
        image = defaultdict(Q)
        for word,c in w.items():
            for i,q in enumerate(word):
                if q[j]:
                    u = list(q)
                    u[j] -= 1
                    u[j-1] += 1
                    v = tuple(sorted(word[:i]+(tuple(u),)+word[i+1:]))
                    image[v] += q[j]*c
        assert not any(image.values())


def evaluate(w,sites):
    def power(q):
        return sum(prod(x**u for x,u in zip(site,q)) for site in sites)
    return sum(c*prod(map(power,word)) for word,c in w.items())


def relation(n,h,a,w):
    # Check membership of the actual leading term in the associated ideal.
    wt = (n-h+2,)+(2,)*(h-1)
    rows = (distinct(p,n) for p in lists(wt) if len(p)>a and small(p,n))
    U = initial(rows)
    den = lcm(*(c.denominator for c in w.values()))
    scaled = {v: int(c*den) for v,c in w.items()}
    assert not reduce_row(scaled,U)[1]


def test(a,b,h):
    wt = (b-h+2,)+(2,)*(h-1)
    free = expand(b,h,b+h)
    check_highest(free,wt)
    # Test the identity on three actual centered configurations.
    for seed in range(3):
        rows = [tuple(((u+2)**(j+1)+seed*(u+1)*(j+1))%17+1 for j in range(h))
                for u in range(b-1)]
        rows.append(tuple(-sum(col) for col in zip(*rows)))
        assert evaluate(free,rows)==0
    # Check the full target with local cap and both possible orders.
    projected = expand(b,h,a)
    assert projected == {p:c for p,c in free.items() if small(p,a)}
    check_highest(projected,wt)
    k = max(h,(b+h+a-1)//a)
    assert min(map(len,projected))==k
    # Construct the proposed source polynomial without using the target relation.
    d = b+h
    sizes = [2]*(k-h)
    old = min(a*h, d-sum(sizes))
    for j in range(k-h):
        sizes[j] += min(a-2,d-old-sum(sizes))
    assert old>=a+h and old+sum(sizes)==d
    extra = tuple((s,)+(0,)*(h-1) for s in sizes)
    w = {tuple(sorted(p+extra)):c for p,c in leading(expand(old-h,h,a)).items()}
    check_highest(w,wt)
    assert set(map(len,w)) == {k}
    if b+h<=9:
        relation(b,h,a,w)
    print(a,b,h,k,len(free),len(leading(projected)),len(w),old-h,flush=True)


if __name__=='__main__':
    print('a b h order determinant-terms first-terms replacement-terms smaller-n')
    for args in [(3,5,2),(4,5,3),(4,6,3),(5,6,4),(6,7,5),(4,10,3),
                 (4,11,3),(4,12,3),(5,17,4),(3,12,2)]:
        test(*args)
