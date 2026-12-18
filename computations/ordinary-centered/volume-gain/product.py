"""Product preservation under subdivision when the balancing gap can be above k."""
from random import Random
from math import isqrt,prod
assert __debug__


def split(a,b,z,tail,k):
    R=len(z)
    v=tail[0] if tail else 0
    reserve=R*v+sum(tail)
    g=[i-j for i,j in zip(z,z[1:]+[v])]
    j=g.index(max(g))+1
    u=j*((60*a+j-1)//j)
    t=b//u
    ns=[u]*(t-1)+[b-(t-1)*u]
    assert min(ns)>=60*a and max(ns)<=121*a and sum(ns)==b
    rest=g.copy()
    totals=[0]*R
    for l,n in enumerate(ns):
        last=l+1==t
        d=[j*((n*x)//(b*j)) for x in g] if not last else rest.copy()
        d[j-1]=0
        left=n*a-sum(i*x for i,x in enumerate(d,1))-int(last)*reserve
        assert left%j==0
        d[j-1]=left//j
        assert min(d)>=0 and 2*b*d[j-1]>=n*g[j-1]
        rows=[sum(d[i:])+int(last)*v for i in range(R)]
        assert all(3*b*rows[i]>=n*z[i] for i in range(k))
        assert (3*b)**(k-1)*prod(rows[1:k])>=n**(k-1)*prod(z[1:k])
        x=rows+(tail if last else [])
        assert x==sorted(x,reverse=True) and sum(x)==n*a
        rest=[x-y for x,y in zip(rest,d)]
        totals=[x+y for x,y in zip(totals,rows)]
    assert not any(rest) and totals==z
    return t,j


def main():
    rng=Random(279851)
    total=pieces=above=tied=boundary=0
    positions=set()
    for a in (800,1800,4400):
        for R in range(4,9):
            for it in range(48):
                b=rng.randrange(120*a+1,a*a)
                k=rng.randint(4,R)
                h=1+it%2
                tail=[a//4]*(a-R)
                if it%3==0:
                    tail[0]=isqrt(a**3)
                if it%5==0:
                    tail=[]
                v=tail[0] if tail else 0
                s=round(a**((3-h)/(k-h)))
                # Keep the k-th part above the scale sqrt(a).
                s=max(s,isqrt(3*a))
                secondary=sorted([s*b+rng.randrange(1+b//3) for _ in range(k-h)],reverse=True)
                if it%4==0: secondary=[s*b]*(k-h)
                rest=secondary+[v]*(R-k)
                m=a*b-sum(tail)-sum(rest)
                z=[m//h+int(i<m%h) for i in range(h)]+rest
                assert z==sorted(z,reverse=True) and z[-1]>=v
                t,j=split(a,b,z,tail,k)
                total+=1
                pieces+=t
                above+=int(j<k)
                positions.add(j)
                tied+=int(len(set(secondary))==1)
                boundary+=int(k==4 and h==1)
    print('Block product checks:',total,'labels,',pieces,'pieces')
    print('Gap above k:',above,'positions:',sorted(positions),'tied groups:',tied)
    print('One macroscopic row and three intermediate rows:',boundary)


if __name__=='__main__':
    main()

