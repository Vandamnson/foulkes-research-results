"""First-twist characters and the exceptional hook with r=1."""
from binary import *
@cache
def H(r,j):
    if j<0 or j>=r or r-j>4:return ()
    return combine((mul(E(4,q),G(3,r-q)),(-1)**(r-j-1-q))for q in range(r-j))
def V(r,j):
    a=add(prod(B(4),add(H(r,j),H(r,j-1))),H(r+1,j),-1)
    if r==1:return add(a,B(5) if j==0 else B(3) if j==-1 else ())
    return add(add(a,mul(B(5),add(H(r-1,j),H(r-1,j-1)))),mul(B(3),add(H(r-1,j),H(r-1,j+1))))
def W(r):
    return combine(((V(r,r-2),1),(prod(B(r+5),B(2),G(2,r-2)),-1),(prod(B(3),B(3),G(3,r-3)),-1)))

def generator(r,w,s):
    if w==1 and s==r+4:return W(r)
    return V(r,2*(r+w)-s)

def sign(P):
    check(P)
    c=hw(P)
    return c.get(2,0)-c.get(0,0)

def certify(f,first,degree):
    n=0
    for r in range(first,40,2):
        assert f(r)>=0,r
        n+=1
    for r in range(40+first%2,52,2):
        a=differences({(j,):f(r+12*j) for j in range(degree+2)})
        assert min(a.values())>=0 and a[degree+1,]==0,(r,a)
        n+=len(a)
    return n

def quartic(d):
    c=hw(G(4,d))
    v=c.get(6,0)-c.get(0,0)+1
    assert v==0,d
    return v

if __name__=="__main__":
    for r in range(2,65):
        assert not any(add(V(r,r-6),mul(B(3),G(3,r-5)),-1))
        assert not any(V(r,r-7))
    print("hook endpoint at offset six through r = 64")
    for l in range(6):
        print("hook offset",l,"checks",certify(lambda r:sign(V(r,r-l)),3 if not l else 1,2))
    print("one two",certify(lambda r:sign(W(r)),1,2))
    print("even quartic",certify(quartic,4,2))
    assert hw(V(1,1))=={4:1,0:1}
    assert hw(V(1,0))=={6:1,4:1,2:1}
    for s in (5,7,9):
        check(mul(D(s,2,3,1),V(1,1)))
        print("second offset at",s,"sites")
    import involution
    for nu in ((4,2),(4,2,2)):
        p=add(involution.direct(9,6,nu),involution.direct(6,9,nu),-1)
        check(p)
        print("ordinary at 6,9",nu,"gain",sum(p))
