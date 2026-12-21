"""Vertical strip bounds and a direct determinant with two coinciding rows."""
from math import factorial, prod
from decimal import Decimal as D, localcontext
from itertools import product, permutations
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"absolute-rows"))
from classes import parts, sign


def transpose(shape):
    return tuple(sum(v>=i for v in shape) for i in range(1,max(shape,default=0)+1))


@cache
def hooks(shape):
    tr=transpose(shape)
    return prod(v-j+tr[j]-i-1 for i,v in enumerate(shape) for j in range(v))


def strips():
    total=terms=strict=0
    for m in range(1,15):
        for shape in parts(m,m):
            h=len(shape)
            lhs=[0]*(h+1)
            for drops in product((0,1),repeat=h):
                a=tuple(u-v for u,v in zip(shape,drops))
                if any(u<v for u,v in zip(a,a[1:])):
                    continue
                # Individual ratios may be fractional. Sum standard tableau counts.
                left=m-sum(drops)
                lhs[sum(drops)]+=factorial(left)//hooks(tuple(u for u in a if u))
            rhs=[1]+[0]*h
            for v in transpose(shape):
                for j in range(1,h+1):
                    rhs[j]+=v*rhs[j-1]
            for j in range(h+1):
                x=lhs[j]*hooks(shape)
                y=rhs[j]*factorial(m-j)
                assert x<=y
                strict+=x<y
                terms+=1
            total+=1
    print("Shapes, vertical strip bounds, strict bounds",total,terms,strict)


def determinant(shape,b):
    h=len(shape)
    def cell(i,j):
        k=shape[i]-i+j
        if k<0:
            return 0
        return b[k]*D(factorial(shape[i]))/D(factorial(k))
    return sum(sign(p)*prod(cell(i,j) for i,j in enumerate(p))
               for p in permutations(range(h)))


def evaluate(k,X,dust):
    # B=sum p_l/(l N^(l-1)) from l=2. Work with factorial-scaled
    # coefficients of (1-t/N)^(-N) times the remaining factors.
    a=10*k
    N=3*a
    shape=(2*k,2*k,k)
    stop=max(shape)+len(shape)
    base=[D(1)]
    for j in range(1,stop):
        base.append(base[-1]*(N+j-1)/N)
    before=determinant(shape,base)
    check=D(prod(factorial(v) for v in shape))/hooks(shape)
    check*=prod(D(N+j-i)/N for i,v in enumerate(shape) for j in range(v))
    assert abs(before/check-1)<D("1.e-37")
    # The compensating p1 exponential and the linear factors for X.
    s=sum(1/x for x in X)/a
    # A first-order ODE for exp(s t)*(1-t/N)^(-N).
    b=[D(1),1+s]
    for i in range(1,stop-1):
        b.append((1+s+D(i)/N)*b[-1]-s*i/N*b[-2])
    for x in X:
        for j in range(stop-1,0,-1):
            b[j]-=j*b[j-1]/(x*a)
    roots=[D(3)*w/(N+w) for w in shape]
    y=dust+sum(roots)
    actual=determinant(shape,b)/before*(-y*s*a).exp()
    limit=prod((-dust/x).exp()*prod(1-w/x for w in roots) for x in X)
    return a,actual,limit


def crossing():
    with localcontext() as ctx:
        ctx.prec=56
        X=(D(1),D(1),D("0.37"))
        dust=D("0.08")
        print("a   determinant crossing   product limit")
        prev=D("Infinity")
        for k in (1,2,4,8,16,32,64,128,256,512):
            a,value,limit=evaluate(k,X,dust)
            print(a,"%.10f %.10f"%(value,limit))
            err=abs(value-limit)
            assert 0<err<prev
            prev=err
        assert err<D("0.0002")


if __name__=="__main__":
    strips()
    crossing()
