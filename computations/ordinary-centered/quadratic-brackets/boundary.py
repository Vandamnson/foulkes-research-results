"""Independent exact check using sum-zero cycle characters plus one-site restriction.
At these labels B+q < 2(a+1), so all increments to the stable value after the
initial, legal label are exactly the unrestricted marked spaces."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from math import factorial,prod

assert __debug__

def parts(n,small=1):
    if n==0:
        yield ()
    for i in range(small,n+1):
        for rest in parts(n-i,i):
            yield (i,)+rest

def determinant(M):
    # Integer Bareiss elimination, using a pivot in the same column.
    n=len(M)
    sign=prev=1
    for i in range(n-1):
        if M[i][i]==0:
            k=next((k for k in range(i+1,n) if M[k][i]),None)
            if k is None:
                return 0
            M[i],M[k]=M[k],M[i]
            sign=-sign
        p=M[i][i]
        for k in range(i+1,n):
            a=M[k][i]
            for j in range(i+1,n):
                M[k][j]=(p*M[k][j]-a*M[i][j])//prev
        prev=p
    return sign*M[-1][-1]
@cache
def cycledata(n):
    z=[]
    for shape in parts(n):
        q=Counter(shape)
        w=factorial(n)//prod(k**m*factorial(m) for k,m in q.items())
        # h(t)=(1-t) prod (1-t^k)^(-m_k) on E_n
        h=[1,-1]+[0]*39
        for k in shape:
            for j in range(k,len(h)): h[j]+=h[j-k]
        z.append((w,tuple(h)))
    assert sum(w for w,_ in z)==factorial(n)
    return z

@cache
def values(n,rho):
    L=len(rho)
    if L>=n:return (0,)*25
    m=tuple(tuple(x-i+j for j in range(L)) for i,x in enumerate(rho))
    a=[0]*25
    for w,h in cycledata(n):
        b=w*determinant([[h[j] if j>=0 else 0 for j in row] for row in m])
        for k in range(25):a[k]+=b*h[k]
    assert all(u>=0 and u%factorial(n)==0 for u in a)
    return tuple(u//factorial(n) for u in a)

def compareLabels(q,a):
    b=a+1
    B=2*a+4-2*q
    assert B+q<2*(a+1)
    cnt=totU=totV=0;record=[]
    for l in range(1,a-1):
        if q==4 and (l>=a-2 or (a>=10 and l>3)): continue
        if q==5 and l!=4:continue
        for parts1 in combinations_with_replacement(range(1,q+1),l-1):
            nu=(q,)+parts1[::-1];p=sum(nu)
            if q<=4 and B+q+(nu[1] if l>=2 else 0)<=a+2*l:continue
            if q==3 and a>=10 and nu[1:]!=(3,)+(2,)*(l-2):continue
            if q==4:
                s=a-1
                if s-4+p+1<3*(s-(2+l)) and p+2*(s-4)<=s*(s-3)+2:continue
            assert 2*B+p<=a*b
            u=values(a,(B,)+nu)[0]-sum(values(a-1,nu)[:B-b])
            v=values(b,(B,)+nu)[0]-sum(values(a,nu)[:B-a])
            assert 0<=u<=v,(q,a,nu,u,v)
            cnt+=1;totU+=u;totV+=v;record.append((v-u,nu))
    print(q,a,cnt,totU,totV,min(record),flush=True)
for a in range(4,13):compareLabels(3,a)
for a in range(5,14):compareLabels(4,a)
compareLabels(5,11)
