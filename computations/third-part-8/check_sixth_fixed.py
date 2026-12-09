"""Construct and certify the third-part-six decomposition for fixed gaps."""
from collections import defaultdict,Counter
from functools import cache
from itertools import product
import sys

# A Laurent polynomial is a dict (T exponent,t exponent) -> integer.
one={(0,0):1}
def clean(P):
    return {m:c for m,c in P.items() if c}
def shift(P,i=0,j=0,c=1):
    return {(r+i,s+j):a*c for (r,s),a in P.items()}
def add(*args):
    R=defaultdict(int)
    for P in args:
        for m,v in P.items():R[m]+=v
    return clean(R)
def mul(*args):
    R=one
    for P in args:
        A=defaultdict(int)
        for (i,j),v in R.items():
            for (k,l),u in P.items():
                A[i+k,j+l]+=v*u
        R=clean(A)
    return R
def binom(i,j):
    return {(0,0):1,(i,j):-1}
def D(n):
    return mul(*(binom(0,2*i) for i in range(1,n+1)))
def divide(P,di,dj):
    # Exact division by 1 - T^di t^dj, taking the least exponent first.
    assert (di,dj)>(0,0)
    if not P:return {}
    out={}
    R=defaultdict(int,P)
    if not di:
        for i in set(x for x,y in P):
            exps=[y for x,y in P if x==i]
            for j in range(min(exps),max(exps)+1):
                a=R[i,j]
                if a:
                    out[i,j]=a
                    R[i,j+dj]+=a
    else:
        for i in range(min(x for x,y in P),max(x for x,y in P)+1):
            for u,j in list(R):
                if u==i and R[i,j]:
                    out[i,j]=R[i,j]
                    R[i+di,j+dj]+=R[i,j]
    assert mul(out,binom(di,dj))==P
    return out
def partitions(n,m):
    if not n:yield ()
    for r in range(1,min(n,m)+1):
        for z in partitions(n-r,r):yield (r,)+z
def raw(x,y,s):
    # D(6) times the normalised raw sector with q^a=T^2, q^b=T^2 q^d.
    out={}
    for part in partitions(s,s):
        k=len(part)
        V=mul(D(6),*(binom(4,2*(x+y-j)) for j in range(k,6)),
              *(binom(2,2*(y-j)) for j in range(k)))
        for size,count in Counter(part).items():
            for j in range(1,count+1):
                V=divide(mul(V,binom(2,2*(x+j-size))),0,2*j)
        out=add(out,V)
    return out
def base(d,u):
    return shift(mul(*(binom(2,-2*j) for j in range(u)),
                     *(binom(2,2*(d-j)) for j in range(6-u))),6,-6-u*(6-u-d))
def ev(P,a):
    Q=defaultdict(int)
    for (i,j),v in P.items():Q[0,i*a+j]+=v
    return clean(Q)
def find_intervals(P,Q,a0):
    # Find a Laurent character C such that P/Q has value C at T=t^a0.
    def diff(R):return {(i-1,j):i*v for (i,j),v in R.items() if i}
    while not ev(Q,a0):
        assert Q and not ev(P,a0)
        P,Q=diff(P),diff(Q)
    A,B=mul(ev(P,a0),{(0,1):1,(0,-1):-1}),ev(Q,a0)
    C={}
    x=max(B)
    while A:
        y=max(A)
        c,r=divmod(A[y],B[x])
        assert not r and y[1]-x[1]>=-20000
        C[y[1]-x[1]]=c
        A=add(A,shift(B,0,y[1]-x[1],-c))
    assert all(C.get(-j,0)==-c for j,c in C.items())
    # Lift each signed interval I_k at a0 to I_(2a+k-2a0).
    return {(j if c>0 else -j)-2*a0:abs(c) for j,c in C.items() if j>0}
def decompose(d):
    h=max(0,(7-d)//2)
    def gap(s):return add(raw(0,d,s),shift(raw(d,0,s),c=-1))
    P=add(gap(6),mul(gap(5),{(0,0):-1,(0,-2):-1}),shift(gap(4),0,-2))
    neigh={}
    for i in range(6-h,0,-1):
        Q=mul(base(d,h+i),D(6))
        c=find_intervals(P,Q,6-h-d-i)
        neigh[i]=c
        # I_(2a+j)=(t^(1-j) T^-2 - t^(1+j) T^2)/(1-t^2)
        C=add(*({(-2,1-j):v,(2,1+j):-v} for j,v in c.items()))
        P=add(P,shift(mul(divide(Q,0,2),C),c=-1))
    E=shift(P,-6,6+h*(6-h-d))
    for j in range(h):E=divide(E,2,-2*j)
    for j in range(6-h):E=divide(E,2,2*(d-j))
    for j in (5,6):E=divide(E,0,2*j)
    assert P==mul(base(d,h),E,binom(0,10),binom(0,12))
    return h,neigh,E

def correction(h,r,i,w):
    # numerator at denominator D(4), with i=1 giving I_(a+w), i=2 giving I_w
    X=[-h-j for j in range(i)]
    if i==1:X.append(w)
    else:assert i==2
    v=shift(mul(*(binom(0,2*k) for k in (2,3,4) if k!=r),
                *(binom(2,2*x) for x in X)),-2,r+1-sum(X))
    if i==2:v=mul(v,{(0,j):1 for j in range(1-w,w,2)})
    return v

# (root order, residue of a, Gaussian distance, auxiliary length offset)
repairs={3:[(4,0,1,-3)],4:[(2,0,1,1)]*3,5:[(3,2,1,3),(4,3,1,-2)]}
def plan(d):
    if d<=5:return repairs[d]
    out=[]
    if d%3==1:out.append((3,1,1,6*((d-2)//6)))
    if d%3==2:out.append((3,2,2,4))
    if d%4==1:out.append((4,3,2,1))
    if d%4==2:out.append((4,2,2,5))
    return out
def adjust(d,h,E,a):
    for r,res,i,w in plan(d):
        if a%r!=res:continue
        v=d-5+h
        assert (a+v+i-1)%r==0
        assert (w if i==1 else v)>=v+i-1-r
        E=add(E,shift(correction(h,r,i,w),c=-1))
    return E
def divides(P):
    for k in range(1,5):
        P=divide(P,0,2*k)
    return True

@cache
def den(n):
    return sum((n-3*k)//4+1 for k in range(n%2,n//3+1,2)) if n>=0 else 0

def certify(d,start):
    h,shifts,E=decompose(d)
    assert start>=6 and all(2*start+k>0 and c>0 for row in shifts.values() for k,c in row.items())
    parity=h*(6-h-d)%2
    assert all((k-1-(h+i)*(6-h-i-d))%2==0 for i,row in shifts.items() for k in row)
    allE=[adjust(d,h,E,a) for a in range(12)]
    for a in range(start,start+48):
        assert divides(ev(allE[a%12],a))
    lo,mid,high=[],[],[]
    for P in allE:
        assert P=={(-i,20-j):v for (i,j),v in P.items()}
        assert all(i in (-4,-2,0,2,4) and j%2==parity for i,j in P)
        assert all(i*start+j>0 for i,j in P if i>0)
        for i,out in ((-4,lo),(-2,mid),(0,high)):
            out.append([(-(j+parity)//2,c) for (u,j),c in P.items() if u==i])
    assert all(sorted(x)==sorted(lo[0]) for x in lo)
    L=max(0,max(v for row in mid+high for v,c in row))
    cut=max(1,2*L-min(v for v,c in lo[0]),L-min(v for row in mid for v,c in row),
            1+max(v for row in high for v,c in row))
    def f(row,n):return sum(c*den(n+i) for i,c in row)
    @cache
    def g(n):return f(lo[0],n)
    @cache
    def m(idx,k):return f(mid[idx],k-L)
    @cache
    def z(idx,h):return f(high[idx],-h)
    def value(h,k):
        idx=(h+k-L)%12
        return g(h+2*k-2*L)+m(idx,k)+z(idx,h)
    floor=-max(v for v,c in lo[0])
    boundary=-min(v for v,c in lo[0])
    for n in range(floor,boundary+12):
        assert g(n)>=0,(d,n,g(n))
        if n>=boundary:
            assert g(n+12)>=g(n) and g(n+24)+g(n)>=2*g(n+12)
    cut=max(cut,start+L)
    count=0
    for u,v in product(range(cut+12),repeat=2):
        if u+v-L<start:continue
        x=value(u,v)
        diffs=[x]
        if u>=cut:diffs.extend((value(u+12,v)-x,value(u+24,v)-2*value(u+12,v)+x))
        if v>=cut:diffs.extend((value(u,v+12)-x,value(u,v+24)-2*value(u,v+12)+x))
        if u>=cut and v>=cut:diffs.append(value(u+12,v+12)-value(u+12,v)-value(u,v+12)+x)
        assert min(diffs)>=0,(d,u,v,u+v-L,diffs)
        count+=1
    return (sum(sum(row.values()) for row in shifts.values()),L,cut,count)
if __name__=='__main__':
    print("gap intervals L cut quadrants")
    total=0
    for d in range(3,31):
        values=certify(d,4*d+4)
        print(d,*values,flush=True)
        total+=values[-1]
    print("quadrants",total)
