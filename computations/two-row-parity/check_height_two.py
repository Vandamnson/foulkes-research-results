"""Exact centered SL2 expansion for three column heights (j,k,2)."""
from check_three_height_one import (A, G, ONE, bracket as b, direct, extract,
                                    genuine, mul, neg, plus)
from collections import Counter, defaultdict
from functools import cache
import sys
from math import gcd, lcm


@cache
def row(j,k,i):
    if not j>=k>=0 or not 0<=i<=j+k:
        return {}
    if k==0:
        return {0:b(j-i+1) if (j-i)%2==0 else b(i-j-1)}
    return {c:p for c in range(1,k+1) if (p:=A(j,k,i,c))}


def q2(d):
    return G(d,2) if d>=0 else G(1-d,2)


def pair(c,i,h,t):
    if t==0:
        return q2(c+h),mul(b(c+h),b(i-c-h)),q2(i-c-h)
    return (mul(b(c+h),b(c+t)),
            plus(mul(b(c+h),b(i-c-t)),mul(b(i-1-c-h),b(c+t+1))),
            mul(b(i-1-c-h),b(i-1-c-t)))


def remove(j,k,r,s):
    # tensor with s_(r,s) by two-variable Pieri, read backwards
    for a in range(r-s+1):
        J,K=j-r+a,k-s-a
        if J>=k-s and K>=0:
            yield J,K


@cache
def coefficients(j,k,i):
    z = defaultdict(list)
    for r,s,h,t in [(0,0,2,0),(1,0,1,2),(1,1,1,3),(2,0,2,0),
                    (1,1,3,0),(2,1,2,3),(2,2,4,0)]:
        for J,K in remove(j,k,r,s):
            for c,p in row(J,K,i-2).items():
                for d,f in enumerate(pair(c,i,h,t)):
                    z[c+d].append(mul(f,p))
    for r,s,h in [(0,0,1),(1,0,2),(1,1,3)]:
        for u,v,f in [(j,k,b(-2)),(j+1,k,b(-1)),(j,k+1,b(-1))]:
            if v>u:
                continue
            for J,K in remove(u,v,r,s):
                for c,p in row(J,K,i-1).items():
                    z[c].append(mul(b(c+h),p,f))
                    z[c+1].append(mul(b(i-c-h),p,f))
    for J,K,f in [(j,k,b(3)),(j+1,k,b(2)),(j,k+1,b(2)),(j+1,k+1,ONE)]:
        for c,p in row(J,K,i).items():
            z[c].append(mul(f,p))
    return {c:p for c,terms in z.items() if (p:=plus(*terms))}


def decomp(p):
    return {u+1:a-p.get(u+2,0) for u,a in sorted(p.items()) if u>=0 and a!=p.get(u+2,0)}


@cache
def cyc(n):
    p={2*n:1,0:-1}
    for d in range(1,n):
        if n%d==0:
            p=div(p,cyc(d))
            assert p
    return p
def div(p,q):
    rem=p.copy()
    deg=max(q)
    out={}
    for i in range(max(p),min(p)+deg-1,-1):
        if i in rem:
            x=rem[i]
            out[i-deg]=x
            for a,b0 in q.items():
                j=i+a-deg
                rem[j]=rem.get(j,0)-x*b0
                if not rem[j]:del rem[j]
    return None if rem else out
def minper(c,s,p):
    a=(c-s)//2
    keep=[]
    for d in range(2,c+1):
        for _ in range(a//d+(c-a)//d):
            q=div(p,cyc(d))
            if not q:
                keep.append(d)
                break
            p=q
    return 2*lcm(*keep)
def shift(p,k):return {i+k:a for i,a in p.items()}
def proj(k,c,l,g0=2):
    N=[plus(coefficients(g+k,k,g+2*k+2-l).get(c,{}),b(3*(g+k)-5) if k==2 and l==2 and c==3 else {}) for g in range(g0,g0+c+1)]
    for s in range(-c,c+1,2):
        N=[N[0]]+[plus(p, neg(shift(prev,s))) for p,prev in zip(N[1:],N)]
    result={}
    for a in range(c+1):
        s=c-2*a
        p=plus(*(shift(n,-s*r-a*(a+1)) for r,n in enumerate(N)))
        if p:
            result[s]=neg(p) if a%2 else p
    return result

def diffs(L):
    while L:
        yield L[0]
        L=[b-a for a,b in zip(L,L[1:])]

def runs(M,P,D):
    return [[i] for i in range(M)]+[list(range(i,i+(1+D)*P,P)) for i in range(M,M+P)]

def certify(k,c,l):
    B=proj(k,c,l)
    if not B:return 0
    if k==2 and c==3 and l==2:
        assert max(max(p) for p in B.values())<6
    M=max(abs(i) for p in B.values() for i in p)+2
    degree=max(c-2,0)
    periods={s:minper(c,s,p) for s,p in B.items()}
    P=lcm(*periods.values())
    lim=2*c*(M+2*P*(degree+1))+M
    tables={}
    for s,p in B.items():
        a=(c-s)//2
        T=[p.get(M-i,0) for i in range(M+lim+1)]
        ds=list(range(1,a+1))+list(range(1,c-a+1))
        ds.remove(1)
        for d in ds:
            for i in range(2*d,len(T)):T[i]+=T[i-2*d]
        tables[s]=T
    def mu(n,w):
        return sum(T[t] for s,T in tables.items() if (t:=M+s*n-w)>=0)
    count=0
    edges=sorted(set([0]+list(range(c,-1,-2))))
    sectors=[(1,s,1,t,r) for s,t in zip(edges,edges[1:]) for r in range(t-s)]
    sectors.append((1,c,0,1,0))
    for i,s,j,t,r in sectors:
        X=runs(M,lcm(*(h//gcd(h,u*i-s) for u,h in periods.items())),degree)
        Y=runs(M,lcm(*(h//gcd(h,u*j-t) for u,h in periods.items())),degree)
        for Xs in X:
            for Ys in Y:
                rows=[list(diffs([mu(i*x+j*y,s*x+t*y+r) for x in Xs])) for y in Ys]
                for col in zip(*rows):
                    d=list(diffs(list(col)))
                    if min(d)<0:
                        raise AssertionError((k,c,l,(i,s,j,t,r),Xs,Ys,d,rows))
                count+=1
    return count


def polar(j,i):
    result={}
    for c in range(4):
        p=mul(G(3,c),b(j-i-3+c*(i-2)))
        if p:
            result[c]=neg(p) if (j-i+c)%2 else p
    return result


def interpolation_checks():
    # k >= 3: for l >= 4, just the input index d=1.  Evaluate where
    # l>k, so the regular indices vanish. Three g's by five I's.
    for g in (6,7,8):
        for i in range(1,7):
            assert coefficients(g+3,3,i)=={}
    for g in (0,1):
        # k=7 gives l>k even at I=6. This also treats the diagonal.
        for i in range(1,7):
            assert coefficients(g+7,7,i)=={}
    for j in (4,5,6):
        assert coefficients(j,2,1)=={}
    # For k=2, d=j-I>=0 and d=-1 separately. Strip off (-1)^d.
    for d in (-1,0,1,2):
        for i in range(5,12):
            j=d+i
            assert coefficients(j,2,i)==polar(j,i)


def scan(limit):
    count=Counter()
    for j in range(2,limit+1):
        for k in range(2,j+1):
            for i in range(1,j+k+3):
                count['slices']+=1
                row_i=coefficients(j,k,i)
                if k==2 and 2<=i<=j+1:
                    assert row_i==polar(j,i),(j,k,i,row_i)
                    count['polar tail defects']+=sum(not genuine(p) for p in row_i.values())
                    continue
                if i==1 or i<j+2:
                    assert not row_i,(j,k,i,row_i)
                bad={}
                if k==2 and i==j+2:
                    bad[3]=b(5-3*j)
                if j==k==2 and i==5:
                    bad[3]=b(-1)
                if j==k>=3 and i==j+2:
                    bad[j-1]=neg(mul(b(2),b(j+2)))
                if j==k>=3 and i==j+3:
                    bad[j+1]=neg(mul(b(2),b(2)))
                for c,p in row_i.items():
                    assert c<=i and c<=k+2
                    if c in bad:
                        rem=plus(p,neg(bad.pop(c)))
                        assert genuine(rem) and not genuine(p),(j,k,i,c,p)
                        if k>=3:
                            assert not rem
                        count['other defects']+=1
                    else:
                        assert genuine(p),(j,k,i,c,decomp(p))
                        count['genuine outside polar tail']+=1
                assert not bad
    print('Sign scan through j =',limit,dict(count),flush=True)


def direct_checks(direct_limit,mmax):
    count=0
    for m in range(3,mmax+1):
        rows=direct(m,(direct_limit+2,direct_limit+1,2))
        for j in range(2,direct_limit+1):
            for k in range(2,j+1):
                for i in range(j+k+3):
                    got=extract(rows,(j,k,2),i)
                    want=plus(*(mul(p,G(m+c,i)) for c,p in coefficients(j,k,i).items()))
                    assert got==want,(m,j,k,i,got,want)
                    if k==2 and 2<=i<=j+1:
                        tail=mul(b(3*m+j-i),G(m,i-3))
                        assert got==(neg(tail) if (j-i+1)%2 else tail)
                    count+=1
    print('Direct identities through j =',direct_limit,'and m =',mmax,count,flush=True)


def run(limit=16,direct_limit=7,mmax=11,cert_limit=6):
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    assert limit>=max(5,cert_limit+1)
    interpolation_checks()
    scan(limit)
    direct_checks(direct_limit,mmax)
    for k in range(2,cert_limit+1):
        cells=sum(certify(k,c,l) for c in range(1,k+3) for l in range(k+1))
        print('Certified k =',k,'cells',cells,flush=True)


if __name__=='__main__':
    run(*map(int,sys.argv[1:]))
