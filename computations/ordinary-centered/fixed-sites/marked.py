"""Check fixed-site separation in (11) and (12) by independent finite expansions."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from full import chi,classes
from cluster import parts

assert __debug__
LIMIT=5
EMPTY=((),())
ZERO=(0,0,0,0)
x,y=F(2,3),F(1,3)


@cache
def letters(d):
    return tuple(x**i*y**j for i in range(d+1) for j in range(d+1-i))


def mul(f,g,ps):
    out=Counter()
    for a,v in f.items():
        for b,w in g.items():
            if ps:
                c=tuple(tuple(sorted(i+j,reverse=True)) for i,j in zip(a,b))
                h=sum(map(sum,c))
            else:
                c=tuple(i+j for i,j in zip(a,b))
                h=sum(c)
            if h<=LIMIT:
                out[c]+=v*w
    return out


def array(d,l,Z,cap):
    # All power sums in the first cycles use the free K series before insertion.
    log=Counter()
    for j in range(1,LIMIT+1):
        log[(j,),()]+=F(1,j*l**(j-1))-(1+x**-j+y**-j)/(j*l**j)
        log[(),(j,)]+=F(1,j*l**(j-1))-(1+x**j+y**j)/(j*l**j)
        if 2*j<=LIMIT:
            log[(j,),(j,)]-=F(1,j*l**(2*j))
    insert=Counter()
    for size in range(1,LIMIT+1):
        for k in range(1,LIMIT//size+1):
            for i in range(size+1):
                j=size-i
                w=sum(t**k for t in letters(d+j-i))
                for a,u in classes(i):
                    for b,v in classes(j):
                        pair=tuple(k*t for t in a),tuple(k*t for t in b)
                        if k==1:
                            if cap:
                                insert[pair]+=(w/sum(letters(d))-1)/(u*v*l**size)
                        else:
                            log[pair]+=w*Z**k/(k*u*v*l**(k*size))
    result=Counter({EMPTY:F(1)})
    f=result.copy()
    for j in range(1,LIMIT+1):
        f=mul(f,log,True)
        for key,w in f.items():
            result[key]+=w/factorial(j)
    if cap:
        kinv=Counter()
        for h in range(LIMIT+1):
            for i in range(h+1):
                for a,u in classes(i):
                    for b,v in classes(h-i):
                        kinv[a,b]+=F((-1)**(len(a)+len(b)),u*v*l**h)
        change=mul(kinv,insert,True)
        change[EMPTY]+=1
        for _ in range(l):
            result=mul(result,change,True)

    def schur(g,h):
        return sum(v*chi(g,a)*chi(h,b) for (a,b),v in result.items()
                   if (sum(a),sum(b))==(sum(g),sum(h)))
    return schur


def direct(d,l,Z,cap):
    # Two variables for each color. Each longer-cycle contribution for a letter u
    # is exp(-u)/(1-u), with coefficient sum_{j=0}^r (-1)^j/j! at order r.
    grid=[v for v in product(range(LIMIT+1),repeat=4) if 0<sum(v)<=LIMIT]
    one=Counter({ZERO:F(1)})
    Td=one.copy()
    result=one.copy()
    for i in range(4):
        a=tuple(int(j==i) for j in range(4))
        for t in (F(1),x,y):
            result=mul(result,{ZERO:F(1),a:-F(1,l)*(t**-1 if i<2 else t)},False)
        if i<2:
            for j in (2,3):
                b=tuple(int(k in (i,j)) for k in range(4))
                result=mul(result,{ZERO:F(1),b:F(-1,l*l)},False)
    series=[sum(F((-1)**j,factorial(j)) for j in range(r+1)) for r in range(LIMIT+1)]
    for a in grid:
        h=sum(a)
        diag=letters(d+sum(a[2:])-sum(a[:2]))
        Td[a]+=(sum(diag)/sum(letters(d)) if cap else F(1))/l**h
        if 2*h<=LIMIT:
            for t in diag:
                fac=one.copy()
                for r in range(2,LIMIT//h+1):
                    fac[tuple(r*i for i in a)]=series[r]*(t*Z/l**h)**r
                result=mul(result,fac,False)
    for _ in range(l):
        result=mul(result,Td,False)

    def schur(g,h):
        a,b=g+(0,)*(2-len(g))
        c,e=h+(0,)*(2-len(h))
        return sum((-1)**(i+j)*result[a+i,b-i,c+j,e-j] for i,j in product((0,1),repeat=2))
    return schur


def main():
    data=Counter()
    for d,l,Z in [(1,1,F(2,5)),(2,4,F(5,6)),(3,5,F(9,8)),(6,7,F(1,3))]:
        vals={}
        for cap in (False,True):
            f=array(d,l,Z,cap)
            g=direct(d,l,Z,cap)
            for size in range(LIMIT+1):
                for i in range(size+1):
                    for a,b in product(parts(i),parts(size-i)):
                        if len(a)>2 or len(b)>2:
                            continue
                        v=f(a,b)
                        assert v==g(a,b),(a,b,v,g(a,b))
                        if cap:
                            data["changed by first-cycle cap"]+=int(v!=vals[a,b])
                        vals[a,b]=v
                        data["exact"]+=1
                        data["two colors"]+=int(bool(a and b))
                        data["two rows on each side"]+=int(len(a)==len(b)==2)
        print("cap",d,"fixed sites",l,"Z",Z,"shapes per expansion",len(vals))
    for key in sorted(data):
        print(key,data[key])
    assert min(data.values())>0


if __name__=="__main__":
    main()
