"""Two linear algebra tests for the induction, by rational elimination."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from spaces import powers, weight, rational_rank

assert __debug__


def outside(v):
    return sum(v[2:])


def move(u,i,n):
    return u[:i]+(u[i]+n,)+u[i+1:]


def projected(pair,w):
    # First receiver only. For two receivers we use the entire symmetric
    # orbit, so the identical test at receiver two follows by interchange.
    out = Counter()
    for p in {pair, pair[::-1]}:
        for i,c in enumerate(w):
            if c:
                v = move(p[0],i,1)
                if outside(v):
                    out[(v,)+p[1:],move(w,i,-1)] += c
    return out


def test(a,b,h,receivers):
    slots = powers(h,a-1)
    J = defaultdict(list)
    for vs,w in product(combinations_with_replacement(slots,receivers),powers(h,b)):
        J[weight(vs+(w,))].append((outside(w),all(map(outside,vs)),projected(vs,w)))
    total = bounded = high = mixed = 0
    for rows in J.values():
        full = rational_rank(v for k,m,v in rows)
        small = rational_rank(v for k,m,v in rows if k<a)
        total += len(rows)
        bounded += len(rows)-full
        excess = sum(k>=a for k,m,v in rows)
        assert full==small+excess
        high += excess
        if receivers==2:
            for cap in sorted({k for k,m,v in rows if k<a and m}):
                low = rational_rank(v for k,m,v in rows if k<cap or k==cap and not m)
                high_rank = rational_rank(v for k,m,v in rows if k<=cap)
                n = sum(k==cap and m for k,m,v in rows)
                assert high_rank==low+n
                mixed += n
    print((a,b,h),"receivers",receivers,"input",total,"solutions",bounded,
          "forbidden high coordinates",high,"mixed at leading degree",mixed)


def directional(h,k):
    # Joint kernel on tridegrees (1,1,k) in x,x',y for the two operators
    # x.d/dy and x'.d/dy. Here h is the retained dimension.
    cols = []
    for a,b,c in product(powers(h,1),powers(h,1),powers(h,k)):
        row = {}
        for i,n in enumerate(c):
            if n:
                row[0,move(a,i,1),b,move(c,i,-1)] = n
                row[1,a,move(b,i,1),move(c,i,-1)] = n
        cols.append(row)
    d = len(cols)-rational_rank(cols)
    assert d==(1 if h==3 and k==1 else 0)
    print("retained dimension",h,"direction degree",k,"joint kernel",d)


if __name__=="__main__":
    for s in ((2,2,3),(3,3,3),(3,4,4),(4,4,3),(4,5,3)):
        for i in (1,2):
            test(*s,i)
    for h in (2,3):
        for k in range(1,4):
            directional(h,k)
