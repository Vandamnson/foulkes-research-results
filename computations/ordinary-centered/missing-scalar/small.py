"""Exceptional short parameters in the proof of Theorem 1."""
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'site-differentiation'))
from steps import mult,centered

assert __debug__
n=0
for s in range(4,6):
    for q in range(3,s):
        x=s-q
        a=s+q-2
        b=a+1
        B=b+x
        assert B+2*q==2*a+3
        for r in range(s-2):
            for rest in combinations_with_replacement(range(1,q+1),r):
                nu=(q,)+rest[::-1]
                tail=(B,)+nu
                A=a*b-sum(tail)
                S=mult(a,b,tail)
                T=mult(b,a,tail)
                assert A>=B and T>=S
                n+=1
                print(a,b,(A,)+tail,S,T)
print('labels',n)
for s in range(3,9):
    nu=(s,)*(s-2)
    i=centered(s-1,0,nu)
    d=mult(s,s,(s,)+nu)
    assert i==d==int(s%2==0)
    print('s',s,'centered input and determinant multiplicity',d)
