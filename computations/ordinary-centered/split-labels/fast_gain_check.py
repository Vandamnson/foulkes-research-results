"""Finite checks of the partition identity in FastGain.md. Standard library only."""
from math import ceil, floor, sqrt, exp, log, pi

SIGMA=pi/sqrt(6)


def rectangles(m,kmax,n):
    """Generate Gaussian rectangle coefficients for m rows and k columns."""
    table=[1]+[0]*n
    yield table
    for k in range(1,kmax+1):
        for i in range(n,k+m-1,-1):
            table[i]-=table[i-m-k]
        for i in range(k,n+1):
            table[i]+=table[i-k]
        yield table


def partitions(n,k,m):
    if n==0:
        yield ()
        return
    if m and n<=k*m:
        for j in reversed(range(1,min(n,k)+1)):
            for tail in partitions(n-j,j,m-1):
                yield (j,)+tail


def check_identity():
    n=36
    counter=0
    for m in (1,2,4,7,12):
        q=[[0]*(n+1) for _ in range(n+1)]
        for k in range(n+1):
            for gamma in partitions(k,n,m):
                largest=gamma[0] if gamma else 0
                for d in range(n+1):
                    idx=k+max(largest-d,0)
                    if idx<=n:
                        q[d][idx]+=1
        p=[t.copy() for t in rectangles(m-1,n,n)]
        for d,t in enumerate(rectangles(m,n,n)):
            for x in range(n+1):
                target=t[x]+sum(p[k][x+d-2*k]
                                for k in range(d+1,(x+d)//2+1))
                assert q[d][x]==target
                counter+=1
    print("exact largest-part identity checks",counter)


def unrestricted(n):
    result=[1]
    for i in range(1,n+1):
        total=0
        k=1
        while (a:=k*(3*k-1)//2)<=i:
            sign=1 if k%2 else -1
            total+=sign*result[i-a]
            if a+k<=i:
                total+=sign*result[i-a-k]
            k+=1
        result.append(total)
    return result


def finite_gain(x, short=False):
    s=sqrt(x)/SIGMA
    h=s
    a=2.0
    if short:
        m=ceil(2*h)
        low,high=h,5*h
        for _ in range(60):
            t=(low+high)/2
            if sum(j/(exp(j/t)-1) for j in range(1,m+1))<x:
                low=t
            else:
                high=t
        s=(low+high)/2
    lo=ceil(s*(log(s)+a))
    hi=floor(s*(log(s)+a+1))
    m=m if short else hi+2
    data=[floor(v*s) for v in (3,4,5,6,7,8,10)]
    data+=list(range(max(1,lo-3),lo+4))
    data=sorted(set(data+[x,x+1]))
    p_m=[1]+[0]*x
    for j in range(1,m+1):
        for i in range(j,x+1):
            p_m[i]+=p_m[i-j]
    if short:
        p=[p_m[i]-(p_m[i-m] if i>=m else 0) for i in range(x+1)]
    else:
        p=unrestricted(x)
    values={d:0 for d in data}
    interval={d:0 for d in data}
    for k,t in enumerate(rectangles(m-1,(x+max(d for d in data if d<=hi))//2,x)):
        for d in data:
            if d>hi:
                continue
            if k<=d:
                values[d]+=t[x-k]
            elif x+d>=2*k:
                values[d]+=t[x+d-2*k]
            if lo<=k<=hi and d<=lo:
                i=x+d-2*k
                assert t[i]>0 and t[i]*2>=p[i]
                interval[d]+=t[i]
    p_restrict=next(v[x] for k,v in enumerate(rectangles(m,lo,x)) if k==lo)
    assert 2*p_restrict>=p_m[x]
    gain=[]
    lower=[]
    for d in data:
        supply=p_m[x-1]
        correction=p_m[x]-supply
        normalization=min(1,exp(d/s)/s)
        small=interval[d] if d<=lo else p_restrict
        if d>=6*s:
            assert 2*correction<=small
        if d<=hi:
            assert small<=values[d]
            full=values[d]
        elif d>=x:
            full=p_m[x]
        else:
            continue
        gain.append((full-correction)/supply/normalization)
        lower.append(small/p_m[x]/normalization)
    assert min(gain)>0 and min(lower)>0
    print(f"X={x:5d} t={s:7.3f} m={m:4d} min scaled gain={min(gain):8.5f} "
          f"min scaled restricted count={min(lower):8.5f}")


if __name__=="__main__":
    assert __debug__
    check_identity()
    for x in (500,1000,2000,4000):
        finite_gain(x)
    for x in (500,1000,2000):
        finite_gain(x,short=True)
