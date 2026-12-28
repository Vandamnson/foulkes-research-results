"""The products on each ray with one large parameter L."""
from functools import lru_cache,cache
from math import comb,lcm
import sys
sys.path.insert(0,'../hook-coefficients')
from narrow import roots,subset_counts,value

def products(S):
    # n, i, j, h, step. 0 denotes the large parameter L.
    for x in range(1,S):
        for h in range(2,5):
            for k in range(1,h+1):
                yield x,S-x,0,h,k
                if 2*x<S:yield 0,x,S-x,h,k
            if h>2 and S-x>=2:
                for k in (-1,-2):
                    yield x,0,S-x,h,k
                    if 2*x>=S:yield 0,x,S-x,h,k
    if S<=51:yield 0,0,S+1,0,0

def lists(case,L):
    n,i,j,h,k=case
    if k==0:
        return tuple(range(1,j)),tuple(range(1,j+1)),L+j-1
    n,i,j=n or L,i or L,j or L
    N=n+i+j+h
    if k>0:
        X=[n,i,j]
        E=[n+i+a for a in range(1,k+1)]+[n+j+a for a in range(k,h+1)]
    else:
        X=[n,i+1,j-(k==-2)]
        E=[n+i+a for a in range(1,h+1+(k==-2))]
    top=max(X)
    X.remove(top)
    I=list(range(top-L+1,N-L+1))
    J=[v for x in X for v in range(1,x+1)]
    for e in E:
        if e>top:I.remove(e-L)
        else:J.append(e)
    assert len(I)+1==len(J)
    assert max(J)<100
    return tuple(I),tuple(sorted(J)),N

def profiles(S):
    seen=set()
    if S>49:
        yield lists((0,0,S+1,0,0),0)
        return
    for a in products(S):
        I,J,N=lists(a,1000)
        assert lists(a,1001)==(I,J,N+1)
        key=I,J,N-1000
        if key in seen:continue
        seen.add(key)
        yield key

roots=cache(roots)
counts=lru_cache(128)(subset_counts)

@lru_cache(1024)
def short(J,n):
    a=[1]+[0]*n
    for i in J:
        for k in range(i,n+1):a[k]+=a[k-i]
    return a

@lru_cache(512)
def penalty(J):
    return [0]

def costs(J,row,m,n,alpha,U,lo,hi,degree):
    p,e,q=roots(J)
    den=16*n
    c=8*m*alpha
    E=[0]*(degree+1)
    if 8*m>lo:
        assert hi<=8*m
        cap=((hi-8*m)*U+c)//den
        if cap>=min(row):
            vals=short(J,cap-min(row))
            E[0]+=den**degree*q*sum(v*max(vals[:cap-s+1]) for s,v in row.items() if s<=cap)
        return E
    offset=(lo-8*m)*U+c
    cap=-(offset//den)+max(row)
    if cap>0:
        a=penalty(J)
        while len(a)<=cap:a.append(max(a[-1],abs(value(p,-len(a)))))
        E[0]+=den**degree*sum(v*a[s-offset//den] for s,v in row.items() if s>offset//den)
    upper=(hi-8*m)*U+max(c-den*min(row),0)
    num=sum(row.values())
    for i,x in enumerate(e):
        if x:E[i]+=num*x*upper**i*den**(degree-i)
    return E

def error(J0,rows,n,alpha,U,lo,hi,degree):
    # Cost of f_j - f_{d-j} from partial fractions on the whole integer line.
    p,e,q=roots(J0)
    den=16*n
    E=[0]*(degree+1)
    for i,row in enumerate(rows):
        width=max(abs(hi-16*i),abs(lo-16*i))*U
        width+=max(abs(16*i*alpha-den*v) for v in (min(row),max(row)))
        num=sum(row.values())
        for j,x in enumerate(e):
            if x:E[j]+=num*x*width**j*den**(degree-j)
    return E,q

@lru_cache(128)
def vectors(D,a,b):
    rows=[]
    v=[comb(D,k) for k in range(D+1)]
    for j in range(D+1):
        rows.append(v)
        w=[0]*(D+1)
        z=0
        for k,t in enumerate(v):
            w[k]=a*(t-z)+b*z
            z=t-z
        v=w
    return rows

def certify(I,J0,M,limit=701,first=7):
    L=limit-M
    n=len(I)
    alpha=sum(I)+1-sum(J0)
    U=n*L+alpha
    den=16*n
    assert J0[0]==1 and len(J0)==n+1 and 7*U<=8*n*L
    J=J0[1:]
    D=n-2
    p,e,q=roots(J)
    rows=counts(I)
    assert all(8*(n-2*i)*U+16*i*alpha<den*min(row) for i,row in enumerate(rows) if 2*i>n)
    groups=[[0]*(D+1) for i in range((n+1)//2)]
    top=[v*den**(D-j) for j,v in enumerate(p)]
    for i,group in enumerate(groups):
        mom=[0]*len(p)
        for shift,num in rows[i].items():
            z=16*i*alpha-den*shift
            b=num
            for j in range(len(p)):
                mom[j]+=b
                b*=z
        for j in range(len(p)):
            group[j]=(-1)**i*U**j*sum(comb(h,j)*mom[h-j]*top[h] for h in range(j,len(p)))
    for lo,hi in [(first,16)]+[(16*i,min(16*i+16,8*n)) for i in range(1,(n+1)//2)]:
        out=[[0]*(D+1) for _ in range(D+1)]
        for i in range(lo//16+1):
            V=vectors(D,lo-16*i,hi-16*i)
            for j,g in enumerate(groups[i]):
                if not g:continue
                for k,w in enumerate(V[j]):out[j][k]+=g*w
        E=[0]*(D+1)
        for i,row in enumerate(rows):
            if 16*i>hi and (hi-16*i)*U+16*i*alpha<den*min(row):continue
            err=costs(J,row,2*i,n,alpha,U,lo,hi,D)
            for j,t in enumerate(err):E[j]+=t
        if (8*n-hi)*U<=8*n*(L+M):
            assert U>0 and alpha<=n*M
            G,c=error(J0,rows,n,alpha,U,lo,hi,D)
            E=[x+(y*q+c-1)//c for x,y in zip(E,G)]
        v=[0]*(D+1)
        for j in range(D,-1,-1):
            for k in range(D+1):v[k]+=out[j][k]-E[j]*comb(D,k)
            if min(v)<0:
                return lo,hi,j,[k for k,t in enumerate(v) if t<0][:3]
    return True

def run(quick=False,start=16):
    for S in range(start,52):
        cases=list(profiles(S))
        count=fail=0
        for i,(I,J,M) in enumerate(cases):
            if quick and (i%max(1,len(cases)//5) and i!=len(cases)-1):continue
            result=certify(I,J,M)
            if result!=True and result[0]==7:
                result=certify(I,J,M,first=14)
            if result!=True:
                if fail<4:print('failed',I,J,M,result,flush=True)
                fail+=1
            count+=1
        print("S",S,"tested",count,"of",len(cases),"failures",fail,flush=True)
        assert not fail
if __name__=='__main__':run('--quick' in sys.argv)
