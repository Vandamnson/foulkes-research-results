"""Exact prefix, Fourier frame, character, and constant checks."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import comb,factorial
from coefficients import steps

def budget(k,st):
    c=F(100*k-201,100*(k-1))
    assert 2+c*(k-1)==k-F(1,100)
    best=(F(0),0)
    for t in range(3,27*k):
        s=-(-(t-2)*c.denominator//c.numerator)
        val=c*comb(s+k-1,k)/comb(t+k,k+1)
        assert val<=1 and t<=2+c*s
        best=max(best,(val,t))
        st['integer trials for equation (6)']+=1
    if k<7:
        assert best[1]==[8,10,11,14][k-3]
        assert best[0]*1000<=[683,604,578,559][k-3]
        print('rank, exact maximum in finite range, degree',k,*best)
    g=F(1,10000*k*k)
    delta=g/(8*k)
    assert g/4+g/2+2*(k+1)*g<F(5,1000*k)
    if k<=12:
        # One explicit choice of the auxiliary truncation for this rank.
        ck=F(1,8*2**(k-1)*factorial(k-1))
        L=2
        while True:
            A=delta*(L+1)
            if (A>=16 and 2**k/(A*delta**(k-1))<=ck
                and comb((A.numerator-1)//(2*A.denominator)+k,k)>=comb(L+k-1,k-1)):break
            L*=2
        eps=g/(4*A)
        assert A*eps+delta*(k-1)*(1+eps)<=g/2
        st['feasible integer cutoff choices']+=1

def mon(k,t):
    if k==1:yield (t,)
    else:
        for i in range(t+1):
            for u in mon(k-1,t-i):yield (i,)+u

def rem(a,b):
    # Euclidean division by a monic polynomial, increasing degree.
    a=list(a)
    q=[0]*max(0,len(a)+1-len(b))
    for i in reversed(range(len(q))):
        q[i]=a[i+len(b)-1]
        for j,x in enumerate(b):a[i+j]-=q[i]*x
    return q,a[:len(b)-1]

@cache
def cyclo(k):
    f=[-1]+[0]*(k-1)+[1]
    for j in range(1,k):
        if k%j==0:
            f,r=rem(f,cyclo(j))
            assert not any(r)
    return f

def frames(k,st):
    for d in range(1,k):
        p=Counter((i*d)%k for i in range(k))
        _,r=rem([p[i] for i in range(k)],cyclo(k))
        assert not any(r)
        st['Fourier orthogonality checks']+=1
    for t in range(2,7):
        v=set(mon(k,t))
        pure={z for z in v if max(z)==t}
        assert len(pure)==k
        assert all(sum(abs(i-j) for i,j in zip(a,b))>2 for a in pure for b in pure if a!=b)
        v-=pure
        orbs=[]
        while v:
            z=next(iter(v))
            orbit={z[i:]+z[:i] for i in range(k)}
            assert len({sum(p) for p in zip(*orbit)})==1
            v-=orbit
            orbs.append(len(orbit))
        # Every partial shell. Equal diagonal entries after adding Fourier rows.
        end=0
        h=0
        for r in range(comb(t+k-1,k-1)+1):
            while r-end>k:
                end+=orbs[h]
                h+=1
            assert 0<=r-end<=k and end*t%k==0
            assert end*t//k+F((r-end)*t,k)==F(r*t,k)
            st['balanced shell sizes']+=1

@cache
def complete(r,k,t):
    if r<0:return {}
    if r==0:return {(0,)*k:1}
    # Weight polynomial of Sym^r(Sym^t B).
    a=[Counter() for _ in range(r+1)]
    a[0][(0,)*k]=1
    for z in mon(k,t):
        for j in range(1,r+1):
            for m,x in a[j-1].items():a[j][tuple(i+y for i,y in zip(z,m))]+=x
    return a[r]

def rectangular(k,t,j,n,st):
    # Jacobi-Trudi for S_(n^j)(Sym^t B), then the k-letter Weyl formula.
    weights=Counter()
    for d,sgn in steps(j):
        f={(0,)*k:sgn}
        for i in d:
            g=Counter()
            for r,x in f.items():
                for s,y in complete(n+i,k,t).items():
                    g[tuple(a+b for a,b in zip(r,s))]+=x*y
            f=g
        weights.update(f)
    assert min(weights.values())>=0
    least=None
    for v in weights:
        if any(a<b for a,b in zip(v,v[1:])):continue
        m=sum(s*weights[tuple(a+b for a,b in zip(v,d))] for d,s in steps(k))
        assert m>=0
        if not m:continue
        # k times the trace-normalized traceless Casimir.
        cas=k*sum(x*(x+k-1-2*i) for i,x in enumerate(v))-sum(v)**2
        least=cas if least is None else min(least,cas)
        st['positive rectangular constituents']+=1
    # For a balanced unit wedge the cross terms subtract squared matrix entries.
    assert least is not None and least<=n*j*(k*t*(t+k-1)-t*t)
    st['rectangular character checks']+=1

if __name__=='__main__':
    st=Counter()
    for k in range(3,41):budget(k,st)
    for k in range(3,13):frames(k,st)
    for k,t,J,N in [(3,2,4,5),(3,3,3,4),(4,2,3,3)]:
        for j in range(1,J+1):
            for n in range(1,N+1):rectangular(k,t,j,n,st)
    for x,v in sorted(st.items()):print(x,v)
