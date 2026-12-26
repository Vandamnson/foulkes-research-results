"""Test the central kernel on a finite torus grid and the parity repair."""
from math import comb


def test(f,d,k,q):
    c = f*(d+1)-d
    h = d+q
    sizes = tuple(range(h-2,k+1,2))
    # Write z and zw as powers of a primitive 2c-th root.
    Z = [(z,w) for w in (0,c) for z in range(2*c) if (z*c+w*h)%(2*c)==0]
    assert len(Z)==2*c
    for z,w in Z:
        assert all((z*(c+i)+(w-z)*i)%(2*c)==0 for i in sizes)
    for dn in range(-4,5):
        for dx in range(-5,6):
            de = c*dn+dx
            assert all((z*de+(w-z)*dx)%(2*c)==0 for z,w in Z)==((dx-h*dn)%2==0)
    # Both list lengths admit the final contraction pivots.
    odd = tuple(i for i in range(d,k+1) if (i-h)%2==1)
    num = {i:comb(k,i)*comb(f+i-d-1,f-1) for i in odd}
    assert num[h+1]>k*f and h-1 in odd
    Q = sum(num.values())
    x = sum(i*n for i,n in num.items())
    assert {(x-omit*(h+1)-k*f-h*(Q-omit))%2 for omit in (0,1)}=={0,1}


if __name__ == "__main__":
    count = 0
    for f in range(3,11):
        for d in range(9):
            for k in (d+4,d+5,d+6,d+9):
                for q in (2,3):
                    if d+q>k-2:
                        continue
                    test(f,d,k,q)
                    count += 1
    print("kernel and list checks",count)
    count = 0
    for g in range(2,8):
        for d in range(8):
            for t in range(1,6):
                f = t+g
                c = f*(d+1)-d
                for a in range(20,120):
                    b,p = a+g,a-d
                    JplusDelta = t*p+(g+d)*a
                    assert JplusDelta==f*p+d*b
                    for delta,extra in ((0,0),(2,1),(4,-3)):
                        x = JplusDelta-delta-extra
                        e = f*(p+b*(d+1))-delta
                        assert divmod(e-x-extra,c)==(b,0)
                        count += 1
    print("twisted site counts",count)
