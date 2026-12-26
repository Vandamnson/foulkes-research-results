"""Uniform lower bounds used in the strict case and exact small dimensions."""
from math import comb as C


def sym(f,u):
    return C(f+u-1,u) if u>=0 else 0


def check(f,k):
    B4 = C(f,3)+C(f-1,2)+2*(f-2)+2
    assert (f-1)*C(k,2)+B4>=k*k-k+f*f-f
    assert (f-1+int(f==3))*C(k,2)+B4>k*k-k+f*f-f
    assert (C(f+1,2)-1)*C(k,2)>f*f+k*k+k
    assert C(f+2,3)-f>=f and C(f+1,2)-1>=1
    assert 2*C(f+2,3)>3*5


def exact(f,k,d,q,g):
    t,h = f-g,d+q
    assert t>=1 and 2<=h<=k-2 and h+2<=k
    assert min(C(k,h+1),C(k,h-1))>=k
    def diff(u):
        return sym(f,u)-sym(t,u-g)
    assert C(k,h+1)*sym(f,q+1)>k*f
    assert diff(q+1)>=C(f+2,3)-f and diff(q-1)>=f
    assert diff(q)>=C(f+1,2)-1
    assert C(k,h)*diff(q)>=(C(f+1,2)-1)*C(k,2)
    sizes = tuple(range(h-2,k+1,2))
    loss = sum(C(k,i)*diff(i-d) for i in sizes)-len(sizes)-f*f-k*k
    assert loss>0
    assert 2*C(k-2,h-1)>=h*(k-h)
    assert sym(f,q)*C(k-2,h-1)>2*h*(k-h)
    for i in sizes:
        u = i-d
        if u<=2:
            assert diff(u)>[0,0,4][u]
        else:
            assert 3*diff(u)>=2*sym(f,u)>3*5
    return loss


if __name__ == "__main__":
    for f in range(3,81):
        for k in range(4,101):
            check(f,k)
    print("coarse bounds for 3 <= f <= 80 and 4 <= k <= 100")
    for q in (2,3):
        vals = [exact(f,k,d,q,g) for f in range(3,21) for k in range(4,21)
                for g in range(2,f) for d in range(k-g-1) if d+q<=k-2]
        print("q",q,"dimension tests",len(vals),"least exact gain",min(vals))
