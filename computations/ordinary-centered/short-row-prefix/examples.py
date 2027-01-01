"""The exact example, a growing family, and changes at the finite threshold."""
from fractions import Fraction as Q
from math import ceil
from prefix import check, direct, parameters, tri


def family(u):
    assert u % 2 == 0
    a = u**6+1
    b, g, L, l = a+1, 1, 1, 4*u
    B, w = b+u**6, b-2*u**3
    q = a-1
    A = a*b-B-(u-1)*q-(a-u-2)*w
    assert A >= B >= q >= w and w >= 5
    assert all(v % 2 == 0 for v in (b,A,B,q,w))
    H,t,N,C,F = parameters(L,g,l)
    zsum = 2*(u-1)+(l-u+1)*(b-w)
    m = ceil(Q(zsum-1,l))-F
    assert l+1 <= m <= a-L-l+1 and b-t >= m+F
    pk = B-t+(u-1)*(q-t)+(m-u)*(w-t)
    ql = (u-1)*(q-t)+(l-u+1)*(w-t)
    M1, M2 = m*(b-t-C)-tri(m)-pk-1, l*(b-t-m-F+1)-ql-1
    assert M1 == ((u-1)*2+(m-u)*2*u**3-m*C-tri(m))-(B-b+1)
    assert (m-1)*Q(zsum,l)-m*C-tri(m)>B-b+1
    assert M1 > 0 and M2 > 0
    return m,M1,M2


def run():
    a,g,L = 10001,1,1
    lam = [3209046,20002,10000]+[9682]*9997+[0]
    assert all(v % 2 == 0 for v in lam)
    for l in (1,2,3,4,5):
        m,passes,_,_ = direct(a,g,L,l,lam)
        check(a,g,L,l,lam,[1,318,a])
        print("l = %d, last k allowed by second test = %d,"
              " passing k = %d" % (l,m,len(passes)))
    m, passes, _, _ = direct(a,g,L,2,lam)
    assert m == 51 and m in passes
    H,t,N,C,F = parameters(L,g,2)
    d = a+g-t
    m1 = m*(d-C)-tri(m)-sum(v-t for v in lam[1:m+1])-1
    m2 = 2*(d-m-F+1)-sum(v-t for v in lam[2:4])-1
    print("example margins",m1,m2)
    assert (m1,m2) == (1601,1)
    for s in (-1,0,1):
        new = lam.copy()
        new[0] -= m1+s
        new[1] += m1+s
        assert bool(check(a,g,L,2,new,[317,318,319])[0]) == (s < 0)
    for s in (-1,0,1):
        new = lam.copy()
        new[0] -= m2+s
        new[2] += m2+s
        assert direct(a,g,L,2,new)[0] == m-int(s>=0)
    print("one-unit boundary checks",6)
    for u in range(128,1002,2):
        m,x,y = family(u)
        if u in (128,500,1000):
            print("u = %d, m = %d, margins %d and %d" % (u,m,x,y))
    print("growing examples",len(range(128,1002,2)))


if __name__ == "__main__":
    run()
