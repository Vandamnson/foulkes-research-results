"""Polynomial positivity for fixed smaller parts in the fake degree."""
from collections import Counter
from math import comb,factorial,gcd,lcm
from fractions import Fraction as F

def mul(a,b,cut=None):
    c=[0]*((len(a)+len(b)-1) if cut is None else cut)
    for i,s in enumerate(a):
        for j,t in enumerate(b):
            if i+j>=len(c):break
            c[i+j]+=s*t
    return c

def roots(b):
    # Coefficients of partial fractions at one, and absolute upper bounds
    # for the remaining poles in each multiplicity.
    k=len(b)-1
    exact=[0]*(k+1)
    error=[0]*(k+1)
    for d in range(1,max(b)+1):
        h=sum(t%d==0 for t in b)-(d==1)
        if not h:continue
        for a in range(1,d+1):
            if gcd(a,d)>1:continue
            bound=([1] if d==1 else [2,1])
            for t in b:
                if t%d==0:
                    top=t
                    arr=[(-1)**j*comb(t,j+1) for j in range(h)]
                else:
                    top=F(4*min(t*a%d,-t*a%d),d)
                    arr=[comb(t,j) for j in range(h)]
                inv=[1/F(top)]
                for i in range(1,h):
                    v=-sum(arr[j]*inv[i-j] for j in range(1,i+1))/top if d==1 else (
                        sum(abs(arr[j])*inv[i-j] for j in range(1,i+1))/top)
                    inv.append(v)
                bound=mul(bound,inv,h)
            dest=exact if d==1 else error
            for j,z in enumerate(bound):dest[h-j]+=z
    def to_poly(P):
        vals=[F(0)]*k
        g=[1]
        for i in range(k):
            for j,z in enumerate(g):vals[j]+=F(z*P[i+1],factorial(i))
            g=mul(g,[i+1,1])
        return vals
    p=to_poly(exact)
    e=to_poly(error)
    q=lcm(*(v.denominator for v in p+e))
    return [int(q*v) for v in p],[int(q*v) for v in e],q

def value(p,x):
    a=0
    for y in p[::-1]:a=a*x+y
    return a

def addpoly(out,p,left,right):
    D=len(out)-1
    c,A=left
    w,B=right
    if left==right:
        # The polynomial is independent of the position in its strip.
        g=[comb(D,j) for j in range(D+1)]
        for i in range(len(p)):
            v=sum(p[h]*comb(h,i)*c**(h-i)*2**(D-h) for h in range(i,len(p)))*A**i
            for j in range(D+1):out[i][j]+=v*g[j]
        return
    # Homogeneous Horner evaluation with bi-affine numerator.
    U=[[p[-1]]]
    for k in range(D-1,-1,-1):
        n=D-k
        V=[[0]*(n+1) for _ in range(n+1)]
        for i,row in enumerate(U):
            for j,z in enumerate(row):
                V[i][j]+=c*z
                V[i+1][j]+=A*z
                V[i][j+1]+=w*z
                V[i+1][j+1]+=B*z
        for j in range(n+1):V[0][j]+=p[k]*2**n*comb(n,j)
        U=V
    for i,row in enumerate(U):
        for j,v in enumerate(row):out[i][j]+=v

def subset_counts(I):
    cnt=[Counter({0:1})]+[Counter() for _ in I]
    for a in I:
        for i in reversed(range(1,len(cnt))):
            cnt[i].update({s+a:v for s,v in cnt[i-1].items()})
    return cnt

def cert(mode,x,B,L0):
    m=x+B+1
    I=[j for j in range(1,m+1) if j!=B+1 and not(mode and j==x+1)]
    b=list(range(1,x+1))+list(range(1,B+1))
    if mode:b.remove(B-x)
    else:
        b.append(m)
        I.append(-x)
    n=len(I)
    assert n==len(b)
    delta=sum(I)-sum(b)
    D=n-2
    p,e,q=roots(b)
    cnt=subset_counts(I)
    offset=0 if mode else x
    subsets=[]
    extra=[0]
    for w in range(1,offset+sum(i for i in I if i>0)+1):
        extra.append(max(extra[-1],abs(value(p,-w))))
    for i in range((n-1)//2+1):
        row=cnt[i]
        moments=[sum(c*(-s)**j for s,c in row.items()) for j in range(D+1)]
        shifted=[sum(moments[h-j]*comb(h,j)*p[h]
                     for h in range(j,D+1))*(-1)**i for j in range(D+1)]
        bonus=sum(c*extra[offset+s]
                  for s,c in row.items())
        subsets.append((shifted,bonus))
    # At even n, subsets of half the size may give bounded nonnegative arguments.
    even=0
    if n%2==0:
        top=delta//2-min(cnt[n//2])
        if top>=0:
            vals=[1]+[0]*top
            for a in b:
                for i in range(a,len(vals)):vals[i]+=vals[i-a]
            even=sum(q*c*vals[delta//2-s] for s,c in cnt[n//2].items() if 2*s<=delta)
    for j in range(1,(n-1)//2+1):
        lo=(2*j*L0-2*offset,2*j)
        last=j==(n-1)//2
        hi=(n*L0+delta,n) if last else (2*(j+1)*L0-2*offset,2*(j+1))
        assert lo[0]<=hi[0] and lo[1]<=hi[1]
        upper=j+1 if not last else n//2+1
        assert all(hi[0]<=2*i*L0+2*min(cnt[i])-(1 if last else 0)
                   for i in range(upper,n+1))
        out=[[0]*(D+1) for _ in range(D+1)]
        for i in range(j+1):
            left=(lo[0]-2*i*L0,lo[1]-2*i)
            right=(hi[0]-2*i*L0,hi[1]-2*i)
            shifted,bonus=subsets[i]
            addpoly(out,shifted,left,right)
            end=(right[0]-2*min(cnt[i]),right[1])
            assert end[0]>=0 and end[1]>=0
            addpoly(out,[-comb(n,i)*v for v in e],end,end)
            if i==j:addpoly(out,[-bonus],(0,0),(0,0))
            else:assert left[0]>=2*max(cnt[i])
        if last and even:addpoly(out,[-even],(0,0),(0,0))
        if min(map(min,out))<0:
            return False,j,[(a,b) for a,row in enumerate(out) for b,val in enumerate(row) if val<0][:8]
    return True

if __name__=="__main__":
    for m in range(7,30):
        k=0
        for mode in (0,1):
            for x in range(3,m-3):
                B=m-x-1
                if mode and (B<=x or (B-x)%2==0):continue
                ok=cert(mode,x,B,401-m)
                assert ok is True,(mode,x,B,ok)
                k+=1
        print("m",m,"pairs",k)
