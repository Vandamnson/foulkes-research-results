"""Signed slot sums and exact SU(2) integration on the special pencil."""
from collections import Counter
from itertools import permutations, product
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'even-quarter'))
from invariants import groups
assert __debug__


def quadratic():
    # det_K(xD+yE) = -x y^2, det_H((aD+bE)|H) = a^2.
    # Extract z^4 in (a+zc)^2 (b+ze)^4 a^2.
    return [comb(2,i-2)*comb(4,i) if 2<=i<=4 else 0 for i in range(5)]


def cubic():
    # D=sum h_i^3, E(w h_i^2)=1, all other symmetric entries zero.
    # Each enlarged determinant must see exactly one vertical position.
    # A first-system slot chooses at most one vertical position. Every
    # unused vertical is then forced to the appended slot of its determinant.
    sets=groups(3,3)
    options=[[-1]+[j for j,row in enumerate(sets) if k in row] for k in range(6)]
    signs={p:(-1)**sum(x>y for j,x in enumerate(p) for y in p[j+1:])
           for p in permutations(range(4))}
    B=set(range(3))
    answer=[0]*7
    count=0
    for choice in product(*options):
        used={i for i in choice if i>=0}
        if len(used)!=6-choice.count(-1): continue
        count+=1
        for colors in product(range(3),repeat=6):
            coeff=1
            forced=[set(),set()]
            for i,row in enumerate(sets):
                v=tuple(3 if choice[k]==i else colors[k] for k in row)
                if len(set(v))!=3: break
                if 3 not in v:
                    last=3
                else:
                    last,=B.difference(v)
                    if last in forced[i%2]: break
                    forced[i%2].add(last)
                coeff*=signs[v+(last,)]
            else:
                # The squared determinants in the second system require
                # each parity class of appended slots to use all colors.
                for vals in forced: coeff*=factorial(3-len(vals))
                answer[6-len(used)]+=coeff
    assert answer[6]==6*36
    print("cubic admissible vertical placements",count)
    return answer


def binary(a,b,c,d,i,j):
    # Coefficients by exponent of x in (ax+by)^i(cx+dy)^j.
    p=[0]*(i+j+1)
    for s in range(i+1):
        for t in range(j+1):
            p[s+t]+=comb(i,s)*comb(j,t)*a**s*b**(i-s)*c**t*d**(j-t)
    return p


def average(values,A,B,C,D):
    # In L(aD+bE,cD+eE), values[i] multiplies a^i b^(n-i) c^(n-i) e^i.
    # First change the input pair by [[A,B],[C,D]], then use a unitary
    # pair of rows (x,y), (-conj y,conj x) and integrate the square.
    n=len(values)-1
    terms=Counter()
    for i,v in enumerate(values):
        left=binary(A,C,B,D,i,n-i)
        right=binary(C,-A,D,-B,n-i,i)
        for j,p in enumerate(left):
            for k,q in enumerate(right):
                terms[j,k]+=v*p*q
    return sum(F(u*v,(2*n+1)*comb(2*n,j+s))
               for (j,k),u in terms.items() for (s,t),v in terms.items() if j+s==k+t)


if __name__=="__main__":
    for d,values in ((2,quadratic()),(3,cubic())):
        n=2*d
        value=average(values,1,0,0,1)
        assert value>0
        tests=0
        for A,B,C,D in product(range(-2,3),repeat=4):
            if abs(A*D-B*C)>2: continue
            assert average(values,A,B,C,D)==value*(A*D-B*C)**(2*n)
            tests+=1
        print("dimension",d,"balanced coefficients",values)
        print("average",value,"pencil changes",tests,"including singular pairs")
