"""Exact contraction paths from the three-group construction."""
from torus import first,base,lists
from itertools import combinations_with_replacement
from collections import Counter
from random import Random
from runpy import run_path
nonzero=run_path(str(base/'bounded-exceptions'/'adjacent.py'))['nonzero']
events=Counter()
rng=Random(516)


def mixed(x,y):
    return x[0]*y[1]!=x[1]*y[0]


def mul(cols):
    return tuple(map(sum,zip(*cols))) if cols else (0,0)


def step(x,y,j):
    if not nonzero(*x,*y,j):return None
    return (x[0]+y[0]-j,x[1]+y[1]-j)


def triple(groups,c):
    D,H=mul(groups)
    assert min(D,H,*map(sum,groups))>=c>=1
    if c==1:assert any(mixed(groups[0],v) for v in groups)
    if c%2:assert any(d!=h for d,h in groups)
    for i in range(3):
        x,y,z=groups[i],groups[(i+1)%3],groups[(i+2)%3]
        j=min(x[0]+y[0],x[1]+y[1],c)
        for k in (j,j-1):
            if k<0:continue
            t=step(x,y,k)
            if t is None:continue
            u=step(t,z,c-k)
            if u is None:continue
            assert u==(D-c,H-c)
            events['short pair' if j<c else 'direct' if k==c else 'neighbor']+=1
            return u
    raise AssertionError((groups,c))


def route(d,h):
    a=sum(d)
    R=sorted(zip(d,h),key=sum,reverse=True)
    n=list(map(sum,R))
    assert sum(h)==a and n[0]<=a and (a%2==0 or d!=h)
    if n[0]==a:
        events['full column']+=1
        return
    if n[1]+n[2]>a:
        s=next(i for i in range(3,len(R)) if R[i][0]>R[i][1])
        I=[R[1],R[2],R[s]]
        c=sum(mul(I))-a
        left=None
        for k in (c,c-1):
            u=step(R[1],R[2],k)
            if u is not None:
                left=step(u,R[s],c-k)
                if left is not None:break
        assert left
        events['middle direct' if k==c else 'middle neighbor']+=1
    else:
        outside=[R[0]]
        rest=R[1:]
        if d==h:
            p,q=rest[:2]
            rest=rest[2:]
        else:
            p=next(v for v in rest if v[0]!=v[1])
            rest.remove(p)
            q=next((v for v in rest if v[0]==v[1]),None)
            if q is None:q=next(v for v in rest if mixed(p,v))
            rest.remove(q)
        c=a-n[0]
        free=[]
        for v in rest:
            if sum(v)<=c:
                outside.append(v)
                c-=sum(v)
            else:free.append(v)
        I=[p,q]+free
        if c==0:
            assert sum(mul(I))==a
            events['exact']+=1
            return
        if c==1 or len(free)==1:
            G=(p,q,mul(free))
        else:
            free.sort(key=lambda v:v[0]==v[1])
            G=(free[0],free[1],mul([p,q]+free[2:]))
        left=triple(G,c)
    right=mul(list((Counter(R)-Counter(I)).elements()))
    assert sum(left)==a-c and left==right[::-1]


def samples():
    count=0
    for N in (5,6,7,9,12,21,25,47):
        for a in (max(24,2*N+1),max(25,3*N),4*N+7,11*N-1,11*N+1,42*N,157*N+2):
            d=first(a,N)
            for k in range(1,8):
                h=[0]*N
                if k<4:
                    h[:k+1]=[a//(k+1)]*(k+1)
                elif k==4:h=list(d)
                else:
                    for _ in range(k*5):
                        i=rng.randrange(N)
                        h[i]+=rng.randrange((a-sum(h))//4+1)
                h[-1]+=a-sum(h)
                rng.shuffle(h)
                h=tuple(h)
                if (h!=d or a%2==0) and max(map(sum,zip(d,h)))<=a:
                    route(d,h)
                    count+=1
    return count


if __name__=='__main__':
    num=0
    for c in range(1,9):
        choices=[(i,n-i) for n in range(c,c+3) for i in range(n+1)]
        for cols in combinations_with_replacement(choices,3):
            if min(mul(cols))<c:continue
            if c==1 and not any(mixed(cols[0],x) for x in cols):continue
            if c%2 and all(x==y for x,y in cols):continue
            triple(cols,c)
            num+=1
    print('three groups',num)
    num=0
    for a in range(24,31):
        d=first(a,5)
        for h in lists(d,a):
            if h==d and a%2:continue
            if max(map(sum,zip(d,h)))>a:continue
            route(d,h)
            num+=1
    print('complete N=5 unexcluded profiles',num)
    print('further samples',samples())
    print('events',sorted(events.items()))
