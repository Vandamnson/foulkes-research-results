"""Check two-added-sites using cycle class averaging and skew Jacobi-Trudi."""
from ast import literal_eval
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from math import factorial, prod

assert __debug__

def partitions(n,cap=None):
    if not n:
        yield ()
        return
    for t in range(min(cap or n,n),0,-1):
        for suffix in partitions(n-t,t):
            yield (t,)+suffix

def z(mu):
    return prod(d**k*factorial(k) for d,k in Counter(mu).items())

def determinant(m):
    if not m:return 1
    n=len(m)
    sign=old=1
    for i in range(n-1):
        u=next((k for k in range(i,n) if m[k][i]),-1)
        if u<0:return 0
        if u!=i:
            m[u],m[i]=m[i],m[u]
            sign=-sign
        for r in range(i+1,n):
            for c in range(i+1,n):
                m[r][c]=(m[r][c]*m[i][i]-m[r][i]*m[i][c])//old
        old=m[i][i]
    return sign*m[-1][-1]

def standard_trace(lam,cycles):
    # H(t) for the standard representation of a permutation.
    M=sum(lam)+len(lam)+1
    h=[1,-1]+[0]*M
    for d in cycles:
        for t in range(d,len(h)): h[t]+=h[t-d]
    return determinant([[h[v-i+j] if v-i+j>=0 else 0 for j in range(len(lam))] for i,v in enumerate(lam)])

def cycle_strip(lam,mu,d):
    if d==1:return 1
    # Jacobi-Trudi skew value on all d-th roots of unity.
    q=len(lam)
    mu=mu+(0,)*(q-len(mu))
    m=[[int(a-b-i+j>=0 and (a-b-i+j)%d==0) for j,b in enumerate(mu)] for i,a in enumerate(lam)]
    return determinant(m)

def subpartitions(lam,d,target):
    v=[0]*len(lam)
    tail=[sum(lam[i:]) for i in range(len(lam)+1)]
    def walk(i,left,cap):
        if i==len(lam):
            if left==0:yield tuple(x for x in v if x)
            return
        low=max(0,left-tail[i+1],lam[i+d] if i+d<len(lam) else 0)
        high=min(lam[i],cap,left)
        for x in range(low,high+1):
            if x*(len(lam)-i)<left:continue
            v[i]=x
            yield from walk(i+1,left-x,x)
    yield from walk(0,target,target)

@cache
def skew_trace(lam,cycles,minimum):
    # s_lam[DP-1] with each cycle's common slot degree at least minimum.
    # Zero cycles leaves the single negative alphabet -1.
    if not cycles:return (-1)**len(lam) if all(v==1 for v in lam) else 0
    extra=sum(lam)-minimum*sum(cycles)
    if extra<0:return 0
    d=cycles[0]
    ans=0
    for b in range(extra//d+1):
        subtotal=sum(lam)-d*(minimum+b)
        for mu in subpartitions(lam,d,subtotal):
            sign=cycle_strip(lam,mu,d)
            if sign:ans+=sign*skew_trace(mu,cycles[1:],minimum)
    return ans

def average(m,q,fun):
    total=0
    for cycles in partitions(m):
        total+=factorial(m)//z(cycles)*(-1)**((m-len(cycles))*q)*fun(cycles)
    assert total%factorial(m)==0
    return total//factorial(m)

def coverage(N=80):
    seen=set()
    for a in range(4,N+1):
        for s in range(2,a//2+1):
            for g in range(2,s+1):
                h=s-g
                for L in range(a):
                    if L>s and (a,s,L)!=(4,2,3):continue
                    if L>=3 and 2*L-3>=s and (a,s,L)!=(4,2,3):continue
                    if a-L>=4 and s-h<=a-L-2:continue
                    seen.add((a,s,L,h))
    return sorted(seen)

def labels():
    for a,s,L,h in coverage():
        assert h==0
        q=a+s
        for x in combinations_with_replacement(range(1,q+1),a-2):
            tail=(q,)+x[::-1]
            if sum(max(v-a,0) for v in tail)+s>a:continue
            first=a*q-sum(tail)
            if first-q-a*s+a!=L:continue
            yield a,s,L,(first,)+tail

def run():
    data={}
    for line in open('finite.txt'):
        if not line[0].isdigit():continue
        key,ms,_=line.split('|')
        a,s,L,lam=key.strip().split(' ',3)
        data[literal_eval(lam)]=tuple(map(int,ms.split()))
    print('Uncovered quadruples (a,s,L,h)',coverage())
    seen=set()
    for a,s,L,lam in labels():
        seen.add(lam)
        q=a+s
        rho=tuple(q-x for x in lam[:0:-1] if x<q)
        m=average(a,q,lambda cycles:standard_trace(rho,cycles))
        J=average(a+1,q,lambda cycles:skew_trace((q,)+rho,cycles,s))
        print((a,s,L),lam,m,J,flush=True)
        assert (m,J)==data[lam]
    assert seen==set(data) and len(seen)==13
    print('All thirteen pairs agree by cycle-class averaging.')
if __name__=='__main__':run()
