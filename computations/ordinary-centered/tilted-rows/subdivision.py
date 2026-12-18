"""Test the subdivision at disparate endpoint sizes, including repeated parts."""
from random import Random
assert __debug__


def subdivide(a,b,lam):
    r=len(lam)
    u=r*((10*a+r-1)//r)
    k=b//u
    sizes=[u]*(k-1)+[b-(k-1)*u]
    assert k>=1 and sum(sizes)==b and min(sizes)>=10*a and max(sizes)<=21*a
    g=[x-y for x,y in zip(lam,lam[1:])]
    remains=g.copy()
    parts=[]
    for i,n in enumerate(sizes):
        a_i=[r*((n*t)//(b*r)) for t in g] if i+1<k else remains.copy()
        assert min(a_i)>=0
        remains=[x-y for x,y in zip(remains,a_i)]
        numerator=n*a-sum((j+1)*v for j,v in enumerate(a_i))
        assert numerator%r==0
        last=numerator//r
        x=[last]
        for v in reversed(a_i):
            x.append(x[-1]+v)
        x=tuple(reversed(x))
        assert sum(x)==n*a and x==tuple(sorted(x,reverse=True))
        if i+1<k:
            assert b*last>=n*lam[-1]
        else:
            assert 2*b*last>=n*lam[-1]
        parts.append(x)
    assert tuple(map(sum,zip(*parts)))==lam and max(remains)==0
    return len(parts)


def run():
    gen=Random(725103)
    trials=count=ties=ones=0
    for a in [80,141,229,500,1024]:
        for r in range(3,13):
            for i in range(60):
                b=[20*a+1,20*a+2,a*a-1,gen.randrange(20*a+1,a*a)][i%4]
                N=a*b
                # Assign at least half the mass evenly. The rest includes ties.
                weights=[gen.randrange(1,8) for _ in range(r)] if i%7 else [1]*r
                weights.sort(reverse=True)
                v=[N//(2*r)+N*w//(2*sum(weights)) for w in weights]
                v[0]+=N-sum(v)
                assert sum(v)==N and all(x>=y for x,y in zip(v,v[1:]))
                k=subdivide(a,b,tuple(v))
                trials+=1
                count+=k
                ones+=int(k==1)
                ties+=int(len(set(v))<r)
    print('Subdivisions:',trials,'labels,',count,'pieces,',ties,'with ties,',ones,'single pieces')


if __name__=='__main__':
    run()

