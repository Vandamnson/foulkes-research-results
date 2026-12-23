"""Compare Euler characters on ordered roots from the two resolutions."""
from functools import cache
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import G, add, mul, wedge, hw
assert __debug__


def clean(p):
    if not any(p):
        return ()
    a = next(i for i,c in enumerate(p) if c)
    return tuple(p[a:len(p)-a])


def minus(p):
    return tuple(-x for x in p)


@cache
def line(d,c):
    # Euler of O(c) on P^d. The determinant of U_d is trivial for SL_2.
    if c>=0:
        return tuple(G(d,c))
    if c>=-d:
        return ()
    p = G(d,-c-d-1)
    return minus(p) if d%2 else tuple(p)


def product(*args):
    p = (1,)
    for x in args:
        p = mul(p,x)
    return tuple(p)


@cache
def roots(gamma,c):
    return product(*(line(1,c-g) for g in gamma))


@cache
def divisor(s,i,u,k,l):
    if i==0:
        return (1,)
    ans = ()
    for j in range(l+1):
        val = product(wedge(s,l-j),G(s-i,j),G(i,u+k-1-j))
        ans = add(ans,val,(-1)**j)
    ans = clean(ans)
    assert all(t>0 for t in hw(ans).values())
    assert max(hw(ans),default=-1)<=l*(s-l+1)+i*(u+k-1)
    return ans


def by_divisor(s,i,u,k,gamma):
    z = ()
    for l in range(i+1):
        p = product(roots(gamma,s+u+k-l),divisor(s,i,u,k,l))
        z = add(z,p,(-1)**(i-l))
    return clean(z)


def by_diagonal(s,i,u,k,gamma):
    z = ()
    positive = 0
    for h in range(s+1):
        X = product(line(s-i,u+k+i-h),line(i,-h))
        if not X:
            continue
        if h==0:
            z = add(z,product(X,roots(gamma,s-i)))
            continue
        assert i<h<=u+k+i
        for l in range(s-h+1):
            d = s-h-l
            x = h-i-1
            val = product(X,wedge(s,d),roots(gamma,d+x))
            if not val:
                continue
            v = sum(g>=d+x+2 for g in gamma)
            assert all(g!=d+x+1 for g in gamma)
            if i+v>h+l:
                positive += 1
                assert len(val)-1+(u+i)*(k-i) <= ((s+u)*(s+k)-s*s
                                                     +sum(gamma)+(max(gamma)+i)**2)
            z = add(z,val,(-1)**(h+l))
    return clean(z),positive


def main():
    count = support = positive = virtual = 0
    for s in range(3,9):
        for k in range(1,min(3,s-2)+1):
            for u in range(k):
                for i in range(1,k+1):
                    choices = set(combinations_with_replacement(range(min(s-i,2)+1),s))
                    for q in range(3,s-i+1):
                        for j in range(1,s+1):
                            choices.add((0,)*(s-j)+(q,)*j)
                    for gamma in sorted(choices):
                        left = by_divisor(s,i,u,k,gamma)
                        right,extra = by_diagonal(s,i,u,k,gamma)
                        assert left==right,(s,i,u,k,gamma)
                        count += 1
                        support += bool(left)
                        positive += extra
                        virtual += any(w<0 for w in hw(left).values())
    print("ordered-root comparisons",count,"nonzero",support)
    print("terms of positive total degree",positive)
    print("Euler characters with negative highest coefficients",virtual)


if __name__=="__main__":
    main()
