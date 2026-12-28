"""Partial fractions on scaled intervals for unbounded hook parameters."""
from profiles import *
from math import comb,lcm
import sys
sys.path.insert(0,'../hook-coefficients')
from narrow import roots,subset_counts,value
from functools import cache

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

def costs(J,row,m,h,n,alpha,U,lo,hi,degree):
    # For fixed subset size, handle the two ends and nonprincipal poles.
    p,e,q=roots(J)
    den=16*n
    c=8*(m*alpha-n*h)
    E=[0]*(degree+1)
    if 8*m>lo:
        assert hi<=8*m
        cap=((hi-8*m)*U+c)//den
        if cap>=min(row):
            assert 1 in J or cap==min(row)
            vals=short(J,cap-min(row))
            E[0]+=den**degree*q*sum(v*vals[cap-s] for s,v in row.items() if s<=cap)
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

def prepare(a,task):
    n,alpha,items=orders(a,task)
    S=a.x+a.b
    L=a.starts()
    U=n*L+alpha
    assert 7*U<=8*n*(L-S)
    # Every nonconstant slope starts beyond the initial range.
    assert all((not s or s*L+c>=L-S) and min(I)+L>=L-S for _,s,c,I,J in items)
    D=max(len(J)-2 for _,s,c,I,J in items)
    den=16*n
    common=lcm(*(roots(J)[2] for _,s,c,I,J in items))
    groups=[[0]*(D+1) for i in range(n+1)]
    rows=[]
    for sign,s,c,I,J in items:
        p,e,q=roots(J)
        factor=common//q
        for i,row in enumerate(counts(I)):
            m=s+2*i
            start=(8*n-8*m)*U+8*(m*alpha-n*c)-den*min(row)
            if m>n:
                assert start<0
                continue
            rows.append((m,c,J,row,factor))
            if m==n:continue
            mom=[0]*len(p)
            for shift,num in row.items():
                z=8*(m*alpha-n*c)-den*shift
                b=num
                for j in range(len(p)):
                    mom[j]+=b
                    b*=z
            top=[v*den**(D-j) for j,v in enumerate(p)]
            mul=factor*sign*(-1)**i
            for j in range(len(p)):
                groups[m][j]+=mul*U**j*sum(comb(h,j)*mom[h-j]*top[h]
                                           for h in range(j,len(p)))
    return n,alpha,U,D,groups,rows

@lru_cache(128)
def vectors(D,a,b):
    # Coefficients of (a+b*x)^j (1+x)^(D-j).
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

def certify(a,task):
    n,alpha,U,D,groups,rows=prepare(a,task)
    for lo,hi in [(7,8)]+[(8*i,8*i+8) for i in range(1,n)]:
        out=[[0]*(D+1) for _ in range(D+1)]
        for m in range(lo//8+1):
            V=vectors(D,lo-8*m,hi-8*m)
            for j,g in enumerate(groups[m]):
                if not g:continue
                for k,w in enumerate(V[j]):out[j][k]+=g*w
        E=[0]*(D+1)
        for m,c,J,row,factor in rows:
            if 8*m>hi and (hi-8*m)*U+8*(m*alpha-n*c)<16*n*min(row):continue
            err=costs(J,row,m,c,n,alpha,U,lo,hi,D)
            for j,t in enumerate(err):E[j]+=factor*t
        v=[0]*(D+1)
        for j in range(D,-1,-1):
            for k in range(D+1):v[k]+=out[j][k]-E[j]*comb(D,k)
            if min(v)<0:
                return lo,hi,j,[k for k,t in enumerate(v) if t<0][:3]
    return True



def run(quick=False):
    for S in range(4,42):
        done=0
        count=0
        for a,t in tasks(S):
            if t=='Z' and a==Profile(1,2,3,2):continue
            count+=1
            if quick and S>10 and (S%5!=0 or done):continue
            result=certify(a,t)
            if result!=True:print('failed',a,t,result)
            else:done+=1
        if not quick or done:
            print("S",S,"checked",done,"of",count)
        if not quick and done!=count:raise ArithmeticError(S)

if __name__=='__main__':run('--quick' in sys.argv)
