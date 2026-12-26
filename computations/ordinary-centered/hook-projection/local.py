"""Rank tests for residual binary words. Each row is a necessary equation."""
from outside import *
P=1000003


@cache
def unit(d,h,y):
    return tuple(comb(h,i)*comb(d+i,y) for i in range(h+1))


@cache
def product(cols):
    if not cols:return (1,)
    tail=product(cols[1:])
    c=unit(*cols[0])
    a=[0]*(len(tail)+len(c)-1)
    for j,x in enumerate(c):
        if x:
            for i,v in enumerate(tail):
                a[i+j]+=x*v
    return tuple(a)


@cache
def proj(cols):
    a=product(cols)
    L=lcm(*range(1,len(a)+1))
    return sum((-1)**j*v*(L//(j+1)) for j,v in enumerate(a))


def rows(inside,outside):
    m=len(inside)
    yield [(-1)**i*h for i,(d,h) in enumerate(inside)]
    O=tuple((d,h,d) for d,h in outside)
    for j in range(m):
        r=[]
        for i,(d,h) in enumerate(inside):
            C=tuple((x-(i==k),y-1+(i==k),x-(j==k)) for k,(x,y) in enumerate(inside))
            r.append((-1)**i*d*proj(tuple(sorted(C))+O))
        yield r


def insert(A,u):
    u={j:y%P for j,y in u.items() if y%P}
    while u:
        j=min(u)
        if j not in A:
            q=pow(u[j],-1,P)
            A[j]={i:w*q%P for i,w in u.items()}
            return
        c=u[j]
        for i,w in A[j].items():
            y=(u.get(i,0)-c*w)%P
            if y:u[i]=y
            elif i in u:del u[i]


def candidates(b,t):
    for O,a,z,g in out(b,t):
        if z and (a or g):continue
        r=2-sum(x==3 for x,y in O)
        d=(2,)*(t+2-r)+(3,)*r
        m=b+t-sum(y for x,y in O)
        mass=0
        for h in lists(d,m):
            I=tuple(zip(d,h))
            mass+=permutations_in_classes(I)
            yield I,O
        assert mass==comb(m-1,t+1)


def scan(b,t):
    cnt=Counter()
    bad=[]
    for K,O in candidates(b,t):
        A={}
        for row in rows(K,O):
            insert(A,dict(enumerate(row)))
        cnt[len(K)-len(A)]+=1
        if len(A)<len(K):
            assert (b,t)==(18,3)
            assert sorted(K+O)==[(2,1)]*6+[(3,1),(3,14)] and (3,14) in O
            bad.append((K,O))
    assert len(bad)==2*int((b,t)==(18,3))
    print('b t',b,t,'blocks',sum(cnt.values()),'full rank',cnt[0])
    for K,O in bad:print('  omitted block',K,'outside',O)
    product.cache_clear()
    proj.cache_clear()


if __name__=='__main__':
    for b in range(18,38,2):
        for t in (1,2,3):scan(b,t)
