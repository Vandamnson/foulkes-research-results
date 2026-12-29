"""Small exact checks of two linear algebra calculations in Sections 6 and 7."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb, factorial, prod


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def determinant(l):
    p={}
    for a in permutations(range(l)):
        sign=(-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])
        p[tuple(int(i==a[j]) for j in range(l) for i in range(l))]=sign
    return p


def check(l,m_max):
    det=determinant(l)
    f={(0,)*(l*l):1}
    values=[]
    for m in range(m_max+1):
        p=Counter()
        for a,u in f.items():
            for b,v in det.items():
                p[add(a,b)]+=u*v
        f={a:x for a,x in p.items() if x}
        # Tensor in the last slot is the m-th power of letter 0.
        f1={a+(m,)+(0,)*(l-1):x for a,x in f.items()}
        norm=total=0
        for a,x in f1.items():
            norm+=x*x*prod(factorial(i) for i in a)
            # Swap the last slot with slot 0, then transfer one
            # letter from the last slot into slot 0.
            b=a[-l:]+a[l:-l]+a[:l]
            for j in range(l):
                k=b[-l+j]
                if k:
                    c=list(b)
                    c[-l+j]-=1
                    c[j]+=1
                    y=f1.get(tuple(c),0)
                    total+=x*k*y*prod(factorial(i) for i in c)
        value=Fraction(total,norm)
        assert value==Fraction(m+l,comb(m+l,l-1))<=1
        values.append(str(value))
    print('l',l,'m=0 through',m_max,'compressed scalars',' '.join(values))


def omit_one():
    for d in range(2,65):
        # (J-I)^(-1)=J/(d-1)-I. Check the numerator on every
        # coordinate vector, including the exceptional case d=2.
        for j in range(d):
            sums=[int(i!=j) for i in range(d)]
            total=sum(sums)
            assert all(total-(d-1)*x==(d-1)*int(i==j)
                       for i,x in enumerate(sums))
    print('all sums omitting one, exact inversion for D=2 through 64')


if __name__=='__main__':
    omit_one()
    for l,m in ((2,10),(3,6),(4,3)):
        check(l,m)
