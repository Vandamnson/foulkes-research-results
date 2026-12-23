"""Exact arithmetic checks for a moving cutoff and the limiting shape."""
from collections import Counter
assert __debug__


def main():
    counts = Counter()
    for n in range(2,1001):
        a,d,q = 8*n**3,2*n,4*n*n
        t = q-d
        p = q+d*(a-3)
        B = q+a*n
        assert 2*B+p<=a*(a+1)
        assert d*t*2*n==a*(2*n-1)
        assert 2*B*d*d*2*n*n==a*a*(2*n*n+1)
        assert 2*d*t<=3*a and 8*B*d*d<=9*a*a
        assert a%2==0 and t%2==0 and q+2*n<=a+1
        assert 2*n+t==q and q+n*a==B
        counts["growing families"] += 1
    # At the boundary of (2), use L=q=2a/d and all later parts d.
    # Check the geometric conclusions of (4), without assuming failure.
    for d in range(2,61):
        for j in range(40,120):
            a = j*d*d
            q = L = 2*j*d
            t = q-d
            p1 = d*(L-3)
            assert d*t==2*a-d*d and p1==2*a-3*d
            assert d*L==2*a and d<q<=a
            assert (d-1)*q+t+d==2*a
            counts["rectangle parameters near equality"] += 1
    # q<=min(d+t,B), d^2 B<=2a^2. Test both branches where d^3
    # is smaller or larger than 2a^2, including d larger than sqrt(a).
    for a in range(2,601):
        for d in range(1,2*a+1):
            t,B = 2*a//d,2*a*a//(d*d)
            q = min(d+t,B)
            assert max(q-t,0)**3<=2*a*a
            counts["moving upper bounds"] += 1
            counts["above square root of a"] += int(d*d>a)
    for key in sorted(counts):
        print(key,counts[key])


if __name__=="__main__":
    main()
