"""Test the two projections by matrix entries of the binary invariant projector."""
from functools import cache
from math import comb,lcm
from random import Random
rng=Random(23466)


@cache
def local(n,x,y):
    # Divided raising by k, then divided lowering by x+k-y.
    return tuple((k,comb(n-x,k)*comb(x+k,y)) for k in range(max(0,y-x),n-x+1))


def entry(n,x,y):
    a=sum(x)
    assert sum(y)==a and sum(n)==2*a
    out=[1]
    for ni,xi,yi in zip(n,x,y):
        z=[0]*(len(out)+ni-xi)
        for k,c in local(ni,xi,yi):
            for i,v in enumerate(out):
                z[i+k]+=c*v
        out=z
    den=lcm(*range(1,a+2))
    return sum((-1)**k*p*(den//(k+1)) for k,p in enumerate(out))


def test(d,v):
    t=sum(v)
    assert 0<t<d[0]
    f=(sum(d)-t,)+v
    n=tuple(x+y+(d[0] if i==1 else -d[0] if i==0 else 0)
            for i,(x,y) in enumerate(zip(d,f)))
    x=d
    y=(0,d[1]+d[0])+d[2:]
    xx=entry(n,x,x)
    yy=entry(n,y,y)
    xy=entry(n,x,y)
    yx=entry(n,y,x)
    assert xx>0 and yy>0
    det=xx*yy-xy*yx
    assert det>=0 and (det==0)==(v[0]==t),(d,v,det)
    return int(det>0),int(all(v))


def words(l,t):
    if l==1:
        yield (t,)
        return
    for i in range(t+1):
        for v in words(l-1,t-i):yield (i,)+v


if __name__=='__main__':
    for d in [(5,4,5,4,4,4,4),(7,5,6,7,6,5,5),(9,8,7,7,9,7,6)]:
        cnt=rank=full=0
        for t in range(1,d[0]):
            for v in words(len(d)-1,t):
                k,b=test(d,v)
                cnt+=1
                rank+=k
                full+=b
        print('d',d,'tests',cnt,'independent',rank,'all positive',full)
    for N,M in [(8,13),(9,14),(10,15)]:
        for _ in range(12):
            d=(M,)+tuple(rng.randint((2*M+2)//3,M) for i in range(N-1))
            v=[1]*(N-1)
            for _ in range(M-N):v[rng.randrange(N-1)]+=1
            assert test(d,tuple(v))==(1,1)
        print('N M',N,M,'additional full support tests',12)
