"""Direct polynomial tests for the kernel and the exterior identities."""
from itertools import product
import sys
sys.path.insert(0,"../root-contraction")
from cluster import G,add,mul,hw


def plus(*args):
    out=()
    for a in args:
        if a:out=add(out,a)
    return out


def sub(a,b):
    return add(a,b,-1)


def st(i):
    return ((1,)*i if i>=0 else (-1,)*(-i))


def equal(a,b):
    assert not any(sub(a,b)),(a,b)


def theta(i):
    return (1,)+(0,)*(i-1)+(1,)


def exterior(L,j):
    B=lambda r:G(r,L-r)
    A=lambda r:G(r,L-1-r)
    C=lambda r:G(r,L-2-r)
    Z=lambda r:sub(B(r),B(r-1))
    h=(L+1)//2
    equal(sub(mul(st(L),Z(j)),Z(j-1)),
          plus(sub(mul(mul(theta(h-1),st(h-j)),G(j,L+1-j)),B(j)),B(j-2)))
    if j<8:return
    equal(sub(mul(st(L),Z(j)),B(j+1)),
          plus(mul(mul(theta(3*h-2),st(h-j)),A(j-1)),
               sub(mul(st(j),A(j+1)),mul(st(j-1),A(j-2)))))
    equal(sub(mul(st(j),A(j-1)),mul(st(j-1),A(j-2))),
          plus(sub(C(j-1),C(j-3)),mul(mul(theta(h),st(h+1-j)),A(j-2))))


def trial(s,t,x,y):
    L=x+y
    def D(t):
        return sub(mul(G(s+x,y),G(s,x+t)),mul(G(s+y,x),G(s,y+t)))
    direct=sub(mul(st(s+1),D(t)),D(t+1))
    total=()
    def T(i):
        return sub(G(x+i,y-i),G(x-i,y+i))
    for i in range(min(t,y)+1):
        n=s-1-i
        k=t-i
        a=sub(mul(st(x+t),G(x+i+1,y-i)),mul(st(y+t),G(y+i+1,x-i)))
        b=plus(mul(st(L+k),T(i)),mul(st(k-1),T(i+1)))
        equal(a,b)
        piece=mul(mul(G(n,L+t+1),G(i,k)),a)
        if L%2:assert min(hw(piece).values(),default=0)>=0
        total=plus(total,piece)
    equal(direct,total)
    assert min(hw(direct).values(),default=0)>=0


if __name__=="__main__":
    for L in range(3,48,2):
        for j in range(1,(L+1)//2):
            exterior(L,j)
    print("exterior identities at odd lengths through 47")
    count=0
    for t,q,x,d in product(range(4,9),(3,4),range(11),(1,2,3,5,11)):
        trial(t+q,t,x,x+d)
        count+=1
    print("kernel identities and comparisons",count)
