"""Finite comparisons for all heights >=80, all L>=18, and every positive Y.
Use direct integer recurrences and a separate divisor-sum recurrence.
"""
from math import isqrt, comb
from certificate import divide
assert __debug__


def divisor_check(F,lengths):
    s=[0]*len(F)
    for d in lengths:
        for i in range(d,len(F),d):
            s[i]+=d
    for i in range(1,len(F)):
        assert i*F[i]==sum(s[j]*F[i-j] for j in range(1,i+1))


def small(e,extra,B):
    c=80-4*e
    assert B<c
    margins=[]
    for missing in range(1,20+e):
        lengths=list(range(1,20))+[j for j in range(1,20+e) if j!=missing]+extra
        F=[1]+[0]*(c+B)
        for v in lengths:
            divide(F,v)
        divisor_check(F,lengths)
        for i in range(B+1):
            g=sum(comb(i-j+3,3)*F[j] for j in range(i+1))
            k=sum(comb(i-j+4,4)*F[j] for j in range(i+1))
            error=4*(e+1)*((e+B)*g+7*e*e*k)
            margins.append(F[c+i]-error)
    assert min(margins)>0
    print("e",e,"extra hooks",extra,"B",B,"tests",len(margins),
          "minimum margin",min(margins))
    return len(margins)


if __name__=="__main__":
    checks=sum(small(e,[],31) for e in (1,2,3))+small(3,[1,3],38)
    print("Total integer inequalities",checks)
    # Endpoint of the infinite parity argument and a sample of its rounding.
    for h in range(10000,100001):
        s=isqrt(9*h)//5
        assert 5*s*(s+3)<=2*h and (1<<(2*s))>h**8
        assert (s+1)**2<=h
    print("At h=10000, 2^118 =",1<<118,"and h^8 =",10000**8)
    print("Rounding checks on 10000 through 100000 inclusive")
