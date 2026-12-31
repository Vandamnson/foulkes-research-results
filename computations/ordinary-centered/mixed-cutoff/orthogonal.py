"""Compare (6) to the alternating contraction and Weyl characters directly.

Use ranks 3 and 2, with one trailing positive variable and two
negative variables. The left side uses an ordinary monomial count.
The right side uses the dimension and reflection trace on weight zero.
"""
from collections import defaultdict
from functools import cache
from itertools import permutations, product

U_MAX, Z_MAX = 5, 5


def signs(n):
    for p in permutations(range(n)):
        k = sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        yield tuple(x-i for i,x in enumerate(p)),(-1)**k


def multiply(tab, inc, exterior=False):
    """Add a geometric series factor, or one factor 1 - monomial."""
    a,b,z,h,j = inc
    assert z+h+j>0
    out = defaultdict(int,tab)
    for (A,B,Z,H,J),mult in tab.items():
        l = 1
        while Z+l*z<=Z_MAX and H+J+l*(h+j)<=U_MAX:
            out[A+l*a,B+l*b,Z+l*z,H+l*h,J+l*j] += (-1 if exterior else 1)*mult
            if exterior:
                break
            l += 1
    return {key:v for key,v in out.items() if v}


def ordinary(C):
    tab = {(0,0,0,0,0):1}
    for i in range(2,C+1):
        for z in range(i+1):
            if i==2 and not z:
                continue  # restore binary quadratic counts at extraction
            for a in range(i-z+1):
                for j in range(i-1):
                    tab = multiply(tab,(a,i-z-a,z,i-2-j,j))
    for a,b,z in [(1,0,0),(0,1,0),(0,0,1)]:
        for h,j in [(1,0),(0,1)]:
            tab = multiply(tab,(a,b,z,h,j),exterior=True)
    buckets = defaultdict(list)
    for (a,b,z,h,j),v in tab.items():
        buckets[z,h,j].append((a,b,v))

    @cache
    def weight(A,B,Z,H,J):
        val = 0
        for a,b,m in buckets.get((Z,H,J),()):
            x,y = A-a,B-b
            if x>=0 and y>=0 and (x-y)%2==0:
                val += m*(min(x,y)//2+1)
        return val

    def coefficient(c,t,z,h,j):
        return sum(u*v*weight(c+a,c-t+b,z+l,h+e,j+f)
                   for (a,b,l),u in signs(3)
                   for (e,f),v in signs(2))
    return coefficient


def invariant(C):
    torus = reflection = {(0,0,0,0,0):1}
    modes = [(2,2,0)] + [(3,z,3-z) for z in range(4)]
    for i in range(4,C+1):
        for z in range(i+1):
            modes.extend((i,z,w) for w in range(i-z,-1,-2))
    for i,z,w in modes:
        for j in range(i-1):
            h = i-2-j
            torus = multiply(torus,(w,0,z,h,j))
            if w:
                torus = multiply(torus,(-w,0,z,h,j))
            # Fixed by reflection iff opposite weights have equal multiplicities.
            k = 2 if w else 1
            reflection = multiply(reflection,(0,0,k*z,k*h,k*j))

    def weight(t,z,h,j):
        tr = reflection.get((0,0,z,h,j),0) if not t%2 else 0
        zero = sum(torus.get((w,0,z,h,j),0) for w in range(-t,t+1,2))
        assert (tr+zero)%2==0
        return (tr+zero)//2

    def coefficient(t,z,h,j):
        return weight(t,z,h,j)-weight(t,z,h+1,j-1)
    return coefficient


def main():
    tests = zeros = 0
    for C in range(3,8):
        actual = ordinary(C)
        expected = invariant(C)
        top = count = 0
        failure = None
        for c,t,z,U in product(range(2,34,2), range(11), range(Z_MAX+1),
                               range(U_MAX+1)):
            if t+z>c or (t+z+U)%2 or 2*c-t+z<=U:
                continue
            for j in range(U//2+1):
                h = U-j
                x,y = actual(c,t,z,h,j),expected(t,z,h,j)
                if t+3*U+z>c:
                    if x!=y and failure is None:
                        failure=(c,t,z,h,j,x,y)
                    continue
                assert x==y and y>=0,(c,t,z,h,j,x,y)
                tests += 1
                count += 1
                zeros += x==0
                top = max(top,x)
        assert failure is not None
        print('C',C,'checked',count,'max',top,
              'outside range (c,t,z,h,j,left,right)',failure)
    print('total',tests,'zeros',zeros)


if __name__=='__main__':
    main()
