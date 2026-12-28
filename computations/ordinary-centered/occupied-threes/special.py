"""All exceptional rows and adjacent twists. Characters use descending centered weights."""
import sys
from math import comb, factorial
from functools import cache
sys.path.insert(0,'../common-roots')
from cluster import G, add, mul, hw, wedge
assert __debug__

def b(j):return (1,)*j
def U(j):return b(j+1)
def D(n,h,a,c):return add(mul(G(a,c-n),G(n,a-n+h)),mul(G(c,a-n),G(n,c-n+h)),-1)
def T(i,x,y):return add(G(x+i,y-i),G(x-i,y+i),-1)
def check(v,*args):
    bad=[(j,e) for j,e in hw(v).items() if e<0]
    assert not bad,(args,bad[:4])

def early(s,a,c):
    L=a+c-s-1
    return add(add(D(s,-2,a,c),mul(G(3,s-4),D(s+1,1,a,c))),
               mul(mul(b(2),b(L)),D(s,-1,a-1,c-1)),-1)

def FD(seq):
    f=[]
    while seq:
        f.append(seq[0])
        seq=[y-x for x,y in zip(seq,seq[1:])]
    assert min(f)>=0,f
    return f

def edge():
    # The short rational series on one ray.
    A=lambda k:0 if k<0 else k//6+int(k%6!=1)
    for n in range(3,36):
        top=(3*n+3)//2
        assert min(A(j)-sum(A(j-n-a) for a in (1,2,6)) for j in range(top+1))>=0
    print('short ray direct starts 3..35, period 12')
    # Fixed-order quartic products.
    for n in range(40,52):
        widths=[n+j*12 for j in range(3)]
        a=[hw(G(4,k)) for k in widths]
        if n%2==0:
            assert all(m.get(2,0)==0 for m in a)
            FD([m.get(6,0)+m.get(10,0)-m.get(0,0) for m in a])
        else:
            FD([m.get(4,0)-2 for m in a])
    print('quartic progressions',12)
    for n in (7,9):
        check(mul(G(3,n-5),D(n,1,n+2,n+3)),n)
        check(mul(G(3,n-8),D(n,1,n+2,n+3)),n)
    z=early(6,9,10)
    t=D(8,1,9,10)
    check(add(z,t))
    print('exception at n=8, scalar counts',hw(z).get(0,0),hw(t).get(0,0))
    for x,y in ((1,2),(1,4),(2,3)):
        check(early(4,x+5,y+5),x,y)
    print('three short early sums checked')

def fall(a,b):return factorial(a)//factorial(a-b) if a>=b else 0

def syzygy():
    C=add(wedge(3,2),mul(b(7),wedge(4,2)))
    B=add(mul(b(5),U(3)),mul(b(10),U(4)))
    print('n=7, coefficients',hw(mul(b(2),C)),hw(B))
    for j in range(3,14,2):
        row=[sum((-1)**i*comb(3,i)*fall(3,3-i)*fall(3,i)*fall(j-v,i)*fall(v,3-i)
                 for i in range(4)) for v in range(j+1)]
        assert 0 not in row
        print('diagonal',j,row[:(j+1)//2])
    # M=5, i=1, x=5 gives the only exception to the U4 comparison.
    R=()
    for h in range(1,4):
        length=1-4*(3-h)
        term=mul(mul(b(abs(length)),wedge(3,h-1)),G(7,11+h))
        R=add(R,term,(-1)**(3-h)*(1 if length>0 else -1))
    check(mul(mul(U(4),T(1,5,6)),R))
    print('M=5 exception, scalar coefficient',hw(mul(mul(U(4),T(1,5,6)),R)).get(0,0))
    tests=0
    for w in range(3,44,2):
        for x in range(1,w//2+1):
            y=w-x
            check(add(mul(C,D(7,2,7+x,7+y)),mul(B,D(7,1,7+x,7+y)),-1),'n=7',x,y)
            if (x,y) not in ((1,2),(1,4),(2,3)):
                check(mul(G(4,w+1),T(1,x,y)),x,y)
            tests+=1
    print('short exterior ranges',tests)

if __name__=='__main__':
    edge()
    syzygy()
