"""Compare the product identity and cubic Casimir identity coefficient by coefficient."""
from collections import Counter
from fractions import Fraction as Q
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'balanced-flags'))
from check import pts,dim,branch,info
assert __debug__


def verify(x):
    n=len(x)
    d,_,_,v=info(x)
    c=(n*n-1)*v
    D=dim(x)
    counts=Counter()
    marginal=Counter()
    cubic=Counter()
    prediction=Counter()
    for y in branch(x):
        k=sum(x)-sum(y)
        marginal[k]+=dim(y)
        delta=c-n*(n-2)*info(y)[3]-(k-d)**2/(n-1)
        cubic[k]+=dim(y)*delta**3
        for z in branch(y):
            l=sum(y)-sum(z)
            counts[k,l]+=dim(z)
            prediction[k]+=delta**2*(c+(k-d)**2-n*(n-1)*(l-d)**2)*dim(z)
    assert prediction==cubic
    # Clear (n-1)(s-q) and the original mean twist from both sides.
    poly=Counter()
    for (k,l),val in counts.items():
        poly[k,l+1]+=(n-1)*D*val
        poly[k+1,l]-=(n-1)*D*val
    for k,r in marginal.items():
        for l,t in marginal.items():
            val=r*t
            poly[k,l+1]-=(n-1)*val
            poly[k+1,l]+=(n-1)*val
            for i in range(2):
                for j in range(2):
                    poly[k+i,l+j]-=(-1)**(i+j)*(k-l)*val
    assert not any(poly.values()),x

    shifts=[h-d+Q(n-1-2*i,2) for i,h in enumerate(x)]
    p2,p3,p5=[sum(z**j for z in shifts) for j in (2,3,5)]
    den=prod(range(n,n+5))
    formula=24*p5/den+20*p2*p3*(Q(1,den)-Q(1,n*n*(n+1)**2*(n+2)))
    r3,r5=[sum((k-d)**j*val for k,val in marginal.items())/D for j in (3,5)]
    assert r5-10*r3*v*(n-1)/n==formula
    return len(counts),len(marginal)


if __name__=='__main__':
    tests=pairs=levels=0
    for n in range(3,9):
        for size in range(15):
            for x in pts(size,size,n):
                p,l=verify(x)
                tests+=1
                pairs+=p
                levels+=l
    print('Product, third radial moment, fifth cumulant:',tests,'labels,',pairs,
          'level pairs,',levels,'single levels')
    rows=[(4+Q(1,2),6+Q(1,2),Q(1,2)),(4+Q(1,6),6+Q(1,6),Q(1,6)),
          (Q(81,32),Q(31,8),Q(1,8))]
    det=sum(rows[0][i]*(rows[1][(i+1)%3]*rows[2][(i+2)%3]
                       -rows[1][(i+2)%3]*rows[2][(i+1)%3]) for i in range(3))
    assert det
    print('Calibration determinant:',det)

