"""Construct actual binary couplings across the size and parity regimes of the proof."""
from adjacent import nonzero
from collections import Counter
from random import Random
rng=Random(834)
seen=Counter()


def exponents(a,N):
    L=(a+N-1)//N
    assert 192<=N and 2*N<a
    d=[L-1]*(L*N-a)+[L]*(a-(L-1)*N)
    if L>=N-2:
        seen['adjusted']+=1
        m=Counter(d).most_common(1)[0][0]
        i=d.index(m)
        d[i:i+4]=[m-1,m-1,m+1,m+1]
    assert sum(d)==a and 3*min(d)>=2*max(d)
    return d


def pair(u,v,k):
    x,y=u
    z,w=v
    if k==min(x+y,z+w) and (x,y)==(w,z):
        # Complementary monomials have a unique matching term, also at large degrees.
        return (0,0)
    if not nonzero(x,y,z,w,k):return None
    return (x+z-k,y+w-k)


def mixed(u,v):
    return u[0]*v[1]!=u[1]*v[0]


def mul(cols):
    return tuple(map(sum,zip(*cols))) if cols else (0,0)


def choose(cols,a,M):
    big=sorted((u for u in cols if sum(u)>4*M),key=sum)
    small=[u for u in cols if sum(u)<=4*M]
    W=sum(map(sum,big))
    start=[]
    if all(x==y for x,y in cols):
        seen['diagonal']+=1
    elif len(big)>1 or (big and 2*W<=a+12*M):
        key='several' if len(big)>1 else 'one moderate'
        seen[key]+=1
        B=0
        for u in big:
            start.append(u)
            B+=sum(u)
            if B>=W-a: break
        assert B>=W-a and 2*B<=a+12*M
        start.append(small.pop(next(i for i,(d,h) in enumerate(small) if d>h)))
    else:
        seen['one dominant' if big else 'none']+=1
        u=small.pop()
        start.append(u)
        j=next((i for i,v in enumerate(small) if mixed(u,v)),None)
        if j is not None:start.append(small.pop(j))
    s=sum(map(sum,start))
    while s<a:
        v=small.pop()
        start.append(v)
        s+=sum(v)
    if s==a:
        seen['exact']+=1
        return start,0
    if s==a+1 and all(not mixed(start[0],v) for v in start):
        seen['extra']+=1
        v=small.pop()
        start.append(v)
        s+=sum(v)
    assert len(start)>=15 and 1<=s-a<=4*M+1
    return start,s-a


def realize(cols,c,M):
    if c==0:return mul(cols)
    cols=sorted(cols,key=lambda p:p[1])
    zeros=sum(y==0 for x,y in cols)
    if all(x==y for x,y in cols):
        seen['diagonal excess']+=1
        return pair(mul(cols[:6]),mul(cols[6:]),c)
    if c==1:
        seen['one']+=1
        j=next(i for i,v in enumerate(cols) if mixed(v,cols[0]))
        v=cols.pop(j)
        return mul([pair(cols.pop(0),v,1)]+cols)
    if zeros>=7:
        seen['pure']+=1
        return pair(mul(cols[:zeros]),mul(cols[zeros:]),c)
    r=cols[:3]
    if all(not mixed(r[0],v) for v in r) and r[0][0]!=r[0][1] and zeros==0:
        seen['three']+=1
        u=pair(r[0],r[1],2)
        reserve=[pair(u,r[2],k) for k in (0,1)]
        assert all(reserve)
        free=cols[3:]
        if c==2:return mul([reserve[0]]+free)
        e=2
    else:
        seen['pair']+=1
        if zeros:
            i,j=0,zeros
            seen['few zeros']+=1
        else:
            i=0
            j=next(j for j in range(1,len(cols)) if mixed(cols[0],cols[j]))
        v=cols.pop(j)
        u=cols.pop(i)
        reserve=[pair(u,v,k) for k in (0,1)]
        e=0
        free=cols
    assert len(free)>=12 and mul(free)[1]>=c
    A,B=mul(free[:6]),mul(free[6:])
    assert min(A[0],B[0])>=4*M and 1<=c-e<4*M
    for i in (0,1):
        z=pair(A,B,c-e-i)
        if z is not None:
            seen['upper reserve' if i else 'lower reserve']+=1
            return mul([reserve[i],z])
    raise AssertionError((A,B,c,e))


def certificate(d,h,shuffle=True):
    a=sum(d)
    assert sum(h)==a
    cols=list(zip(d,h))
    assert max(map(sum,cols))<=a
    if shuffle:rng.shuffle(cols)
    picked,c=choose(cols,a,max(d))
    left=realize(picked,c,max(d))
    right=mul(list((Counter(cols)-Counter(picked)).elements()))
    assert left==right[::-1] and sum(left)==a-c
    assert pair(left,right,a-c)==(0,0)


def examples(N,L):
    a=N*L
    d=exponents(a,N)
    all_h=[[1]*(N-1)+[a-N+1],[a//2,a-a//2]+[0]*(N-2),
           [a-d[0]-1,d[0]+1]+[0]*(N-2),[L]*N]
    if a%2==0:all_h.append(d)
    count=0
    for h in all_h:
        if max(map(sum,zip(d,h)))<=a and (not a%2 or h!=d):
            certificate(d,h)
            count+=1
    for v in range(1,8):
        b=a-rng.randrange(N)
        d=exponents(b,N)
        h=[b//N]*N
        h[0]+=b-sum(h)
        for k in range(v*17):
            i,j=rng.randrange(N),rng.randrange(N)
            t=rng.randrange(h[i]+1)
            h[i]-=t
            h[j]+=t
        if h==d:
            h[0]+=h[1];h[1]=0
        certificate(d,h)
        count+=1
    print('N L',N,L,'certificates',count)


if __name__=='__main__':
    for N,L in ((192,3),(192,4),(193,7),(192,19),(193,48),(196,109),
                (192,189),(192,190),(192,192),(193,254),(194,359),(201,600)):
        examples(N,L)
    for name in ('upper reserve','lower reserve','few zeros','pure','one','extra','adjusted','three',
                 'diagonal excess','one dominant','several','exact','pair'):
        assert seen[name]>0
    print('branches',sorted(seen.items()))
