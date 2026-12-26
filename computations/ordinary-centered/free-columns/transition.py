"""At m+overlap=2q, compute the increment by a single quadratic profile."""
from ordinary import coef,raw,stable
from finite import parts,chains,jt,cache,down
from collections import Counter


@cache
def quadratics(d,x,y):
    if d==0:return int(x==y==())
    v=0
    for j in range(1,d+1):
        for a,l in down(x,j,2):
            for b,w in down(y,j,2):
                v+=l*w*quadratics(d-j,a,b)
    assert v>=0 and v%d==0
    return v//d


@cache
def residual(x,mu):
    # Remove the intersection by Jacobi-Trudi and horizontal-strip chains.
    r=Counter()
    for h,c in jt(mu):
        for u,l in chains(x,h).items():r[u]+=c*l
    assert min(r.values(),default=0)>=0
    return [(u,v) for u,v in r.items() if v]


def value(q,x,y):
    m=sum(x)
    mu=tuple(min(a,b) for a,b in zip(x,y))
    assert sum(y)==m and m+sum(mu)==2*q
    return sum(u*w*quadratics(m-q,a,b)
               for a,u in residual(x,mu) for b,w in residual(y,mu))


def scan():
    count=pos=0
    for m in range(2,11):
        for x in parts(m,4,m):
            for y in parts(m,4,m):
                z=m+sum(min(a,b) for a,b in zip(x,y))
                if z%2 or z//2<=len(x)+len(y):continue
                q=z//2
                w=value(q,x,y)
                assert coef(q,x,y)==stable(x,y)==coef(q-1,x,y)+w
                count+=1
                pos+=w>0
    print('labels at the first possible change',count,'positive changes',pos)


def exact_case(b,delta,x,s):
    y=(b-delta,s)
    k=b-s
    q=k+1
    assert sum(x)==sum(y) and len(x)+len(y)<q
    e=coef(k,x,y)
    v=coef(q,x,y)
    assert v==stable(x,y)==coef(b-1,x,y)==e+value(q,x,y)
    print('b delta k',b,delta,k,'alpha beta',x,y,'at k and k+1',e,v)
    raw.cache_clear()


if __name__=='__main__':
    scan()
    exact_case(12,0,(6,6,2),2)
    exact_case(12,1,(7,6),2)
    exact_case(14,0,(4,4,4,4,1),3)
    exact_case(14,1,(5,5,4,2),3)
    exact_case(16,0,(6,6,6,1),3)
    exact_case(16,1,(8,2,2,2,2,2),3)
    for s in range(5,10,2):
        b=5*s-1
        x=(s+1,s)+(s-1,)*4+(2,)
        assert value(4*s,x,(b,s))==1
    print('odd family step two through 9, quadratic coefficient one')
