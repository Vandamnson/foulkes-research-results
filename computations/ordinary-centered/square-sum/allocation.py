"""Exact stress test of the adaptive degree subdivision for square-sum tails."""
from fractions import Fraction as Q
from math import isqrt
from random import Random
assert __debug__


def split(a,b,top,tail,K):
    r=len(top)
    m=sum(tail)
    P=sum(v*v for v in tail)
    u=r*((K*(a*a+m)+a*r-1)//(a*r))
    assert (u-r)*a<K*(a*a+m)<=u*a
    if b<2*u:
        ns=[b]
    else:
        k=b//u
        ns=[u]*(k-1)+[b-(k-1)*u]
    assert sum(ns)==b and min(ns)>=20*a and max(ns)<2*u
    diff=[p-q for p,q in zip(top,top[1:])]
    left=diff.copy()
    total=[0]*r
    for i,n in enumerate(ns):
        g=[r*((n*x)//(b*r)) for x in diff] if i+1<len(ns) else left.copy()
        low=tail if i+1==len(ns) else []
        target=n*a-sum(low)
        p=target-sum(j*v for j,v in enumerate(g,1))
        assert min(g)>=0 and p%r==0 and p*4>=n*a
        assert p//r>=max(low,default=0)
        rows=[p//r+sum(g[j:]) for j in range(r)]
        assert sum(rows+low)==n*a
        D=Q(target,n)
        assert a/4<=D<=a
        G=1+(n/D)**2+Q(sum(v*v for v in low),n)/D**2
        assert G<=1+16*Q(n*n,a*a)+16*Q(P,n*a*a)
        total=[p+q for p,q in zip(total,rows)]
        left=[v-w for v,w in zip(left,g)]
    assert total==top and not any(left)
    assert ns[-1]-r>=a
    return len(ns)


def main():
    gen=Random(21367)
    count=pieces=single=spike=dense=costly=0
    for a in (144,350,900,2012):
        for r in range(3,10):
            for j in range(64):
                K=20
                b=gen.randrange(20*a+1,a*a)
                c=gen.randrange(0,4*a)
                tail=[c]*(a-r)
                if j%3==0: tail=sorted([gen.randrange(c+1) for _ in tail],reverse=True)
                if j%4:
                    tail[0]=isqrt((2+j%7)*a**3)
                else:
                    for l in range(min(25,len(tail))):
                        tail[l]=max(c,isqrt(3*a**3)//(l+1))
                assert tail==sorted(tail,reverse=True)
                m=sum(tail)
                H=a*b-m
                g=[0]*(r-1)
                for v in range(r-1):
                    if j%2: g[v]=gen.randrange(H//(4*r*(v+1))+1)
                z=H-sum((i+1)*x for i,x in enumerate(g))
                g[0]+=z%r
                top=[z//r+sum(g[t:]) for t in range(r)]
                assert sum(top)+m==a*b and top[-1]*2*r>=a*b and top[-1]>=tail[0]
                k=split(a,b,top,tail,K)
                count+=1
                pieces+=k
                single+=int(k==1)
                spike+=int(tail[0]**2>a**3)
                dense+=int(m>a*a)
                costly+=int(m>2*a*a and k>1)
    print('Adaptive block allocation:',count,'labels,',pieces,'pieces,',single,'unsplit')
    print('First lower part above a^1.5:',spike,'tail area above a^2:',dense)
    print('Multiple blocks with tail area above 2a^2:',costly)


if __name__=='__main__':
    main()

