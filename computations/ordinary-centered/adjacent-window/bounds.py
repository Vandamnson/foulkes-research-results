"""Check exponent and pivot room at shift one and at the two tight shifts."""
from math import comb as C


def dim(f, i):
    return C(f+i, i+1)


def old(f, i):
    return C(f-2+i, i)


def test(f):
    d = [dim(f, i)-old(f, i) for i in range(7)]
    assert d[0] == f-1 and d[1] >= f
    assert d[2]*6 == f*(f*f+5) and d[2] >= 2*old(f, 2)
    assert d[3] >= 2*old(f, 3) and d[3]-1 > f+4
    assert all(x < y for x, y in zip(d, d[1:]))
    assert dim(f, 2)-f >= old(f, 2)-1
    even_edge = []
    for l in {1, 2, old(f, 2), old(f, 2)//2}:
        gap = d[0]+l*(d[2]-l)-f*f
        if (f, l) == (3, 1):
            assert f+l*dim(f, 2)-f*f-l*l == 3
        else:
            assert gap >= 0
            assert gap or (f, l) == (4, 1)
            even_edge.append(gap)
    b3 = C(f-1, 2)+f
    b4 = C(f, 3)+C(f-1, 2)+2*(f-2)+2
    for r in range(1, f):
        assert ((6+f*(f+3))*(f-r) if r <= f-2 else 6*(1+b3)) > 6*(f-r)*(f+r-1)
    assert 3*(b3-2) >= f*f-f and b4 >= f*f-f
    assert f == 3 or min(3*(b3-2), b4) > f*f-f
    odd, even = [], []
    for k in range(3, 162):
        e = d[0]+C(k, 2)*d[2]-f*f-k*k-k//2+1
        o = k*d[1]+C(k, 3)*d[3]-f*f-k*k-(k+1)//2
        assert min(e, o) > 0
        even.append(e)
        odd.append(o)
        assert k*d[0] >= f and C(k, 2)*d[1] >= k
        assert C(k, 2)*(dim(f, 2)-2) > k*f
        assert b3*C(k, 2)+1 > f*f-f+k*k-k
        assert dim(f, 2)*(k-2+C(k-2, 3)) > k*k-k
        first = (f-1)*k+b4*C(k, 3)-(f*f-f+k*k-k)
        second = dim(f, 1)+dim(f, 3)*C(k-2, 2)-(k*k-k)
        assert min(first, second) >= 0
        if not min(first, second):
            assert k == f == 3
    assert d[1] >= f+1 and 3*d[1] >= 3*f+1
    three = 3*(d[2]-3)-f*f-2
    assert three > 0 and 3*d[3] >= f
    joint = []
    for h in {1, 2, old(f, 3), old(f, 3)//2}:
        assert 2*h*d[2] >= f*(h+2)+1 and 2*d[0] >= f
        low = 2*d[1]+h*(d[3]-h)-2-f*f-4
        assert low > 0
        joint.append(low)
    return min(even_edge), min(even), min(odd), three, min(joint)


if __name__ == "__main__":
    data = [test(f) for f in range(3, 151)]
    print("dimensions 3 to 150 and row counts 3 to 161")
    print("least margins for even edge, even interior, odd interior, three, joint")
    print(*(min(col) for col in zip(*data)))
    print("the even edge uses little-oh at (4,1) and binary restriction at (3,1)")
