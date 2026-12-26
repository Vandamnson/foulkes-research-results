"""Check the two scalar characters with integer exponents of roots of unity."""
from itertools import product


def check(m):
    # z^(m+1) (zw)^m = 1, (zw)^2=1. Use a primitive root of order 2(m+1).
    t = 2*(m+1)
    kernel = [(z,w) for z,w in product(range(t),repeat=2)
              if all(((i+m+1)*z+i*w)%t==0 for i in range(m,m+5,2))]
    assert len(kernel)==t
    checks = 0
    b = 6*(m+3)
    a,p = b-1,b-m
    for delta,H,E in product(range(3),repeat=3):
        G = m*a+p-delta+E-H
        e0 = 2*(p+m*b)-delta
        assert e0-G==(m+1)*b+H-E
        for n,x in product(range(1,5),range(1,9)):
            e = x+(m+1)*n+H-E
            matches = all(((e0-e)*z+(G-x)*w)%t==0 for z,w in kernel)
            assert matches == ((G-x-m*(b-n))%2==0)
            assert ((G-x-m*(b-n))%2)!=((G-x-(m+3)-m*(b-n-1))%2)
            checks += 1
    return checks


if __name__ == "__main__":
    print(sum(check(m) for m in range(3,41)),"character tests, m=3..40")
    for v in range(1,1001):
        b=8*v
        a=b-1
        rows=[(b+4,5*v-1),(b-4,3*v-1),(0,1)]
        assert all(d%2==0 and n>0 for d,n in rows)
        assert sum(d*n for d,n in rows)==a*b and sum(n for d,n in rows)==a
        assert sum(max(d-b-3,0)*n for d,n in rows[:-1])==5*v-1
        assert sum(max(b-2-d,0)*n for d,n in rows[:-1])==6*v-2
        assert sum((d-b+4)*n for d,n in rows[:-1])==4*a+b-4
    print("family v=1..1000")
