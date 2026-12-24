"""Exact diagonal, singleton shift and fixed-level identities at rational radii."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import factorial as fac,prod
assert __debug__


x=Q(5,7)
y=Q(2,5)
z=Q(3,11)
p=Q(4,13)
r=Q(3,10)


@cache
def H(F,k):
    return sum((x**v*y**w*z**u)**k for w in range(F+1)
               for u in range(F-w+1) for v in range(F-w-u+1))


@cache
def diag(F,k):
    return sum((x**(F-w-u)*y**w*z**u)**k
               for w in range(F+1) for u in range(F-w+1))


def main():
    tally=Counter()
    for F in range(0,9):
        for b in (0,1,2,3):
            for i in range(5):
                for j in range(5):
                    d=F-b+j-i
                    for k in (1,2,3):
                        for e in (1,2,4):
                            value=H(d+e,k)-H(d,k)
                            assert value==sum(diag(d+l,k) for l in range(1,e+1))
                            assert value<=e*x**(F-b-i)/((1-y/x)*(1-z/x))
                            tally["diagonal identities and bounds"]+=1
                            tally["negative cap becoming active"]+=d<0 and value>0
            for t in (0,1):
                # Finite truncation, including the last permitted marked degree.
                D,E=5,4
                def term(i,j,s):
                    return H(F-b+j-i+s,1)*p**i*r**j/(fac(i)*fac(j))
                left=sum((i,j)[t]*term(i,j,0) for i in range(D+1) for j in range(E+1))
                right=(p,r)[t]*sum(term(i,j,2*t-1)
                    for i in range(D+t) for j in range(E+1-t))
                assert left==right
                tally["shifted first powers"]+=1
    for x0 in (x,Q(9,10),Q(99,100)):
        for L in range(1,25):
            g=[Q(1)]+[Q(0)]*30
            for v in range(L+1):
                for i in range(1,len(g)):
                    g[i]+=x0**v*g[i-1]
            for i,u in enumerate(g):
                old=g[i-1] if i else 0
                assert 1-old/u==x0**i*(1-x0**L)/(1-x0**(L+i))
                tally["paired counts"]+=1
                if i:
                    wrong=prod((1-x0**(L+1+j))/(1-x0**j) for j in range(1,i))
                    tally["changed if cutoff also increases"]+=old!=wrong
    for k,v in tally.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
