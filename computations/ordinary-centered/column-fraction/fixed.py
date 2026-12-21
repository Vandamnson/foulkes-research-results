"""Return all failures of the strictness rule for fixed L, Y and tau.

Requires 2*(L+sum(tau))+Y >= 4. Sizes grow quickly even for small inputs.
The shorter certificate for Theorem 5 in cones.py does not use this code.
"""
from collections import Counter
from functools import lru_cache
from math import comb,lcm
from rows import coefficients,direct
from cones import differences
assert __debug__


def table(f,d):
    cols=[differences([f(i,j) for j in range(d+1)]) for i in range(d+1)]
    A=[differences(list(v)) for v in zip(*cols)]
    A=list(zip(*A))
    assert all(not A[i][j] for i in range(d+1) for j in range(d+1) if i+j>=d)
    return A


def plus(p,q,m=1):
    return p[0]+m*q[0],p[1]+m*q[1]


def shift(v):
    return [x+y for x,y in zip(v,list(v[1:])+[0])]


def line(v,O,X,report,stats):
    assert any(v) and next(x for x in reversed(v) if x)>0
    while min(v)<0 or v[0]<=0:
        if v[0]<=0:
            report(O,v[0])
        O=plus(O,X)
        v=shift(v)
        stats["line steps"]+=1
    stats["lines"]+=1


def check_quadrant(value,O,X,Y,d,report,stats):
    stack=[(O,X,Y)]
    while stack:
        O,X,Y=stack.pop()
        A=table(lambda i,j:value(plus(plus(O,X,i),Y,j)),d)
        assert any(x for row in A for x in row)
        # If a componentwise maximal nonzero coefficient is negative,
        # subdivide into two unimodular cones along the sum of the rays.
        terms=[(i,j,x) for i,row in enumerate(A) for j,x in enumerate(row) if x]
        if any(x<0 and not any(k>=i and l>=j and (k,l)!=(i,j)
                                for k,l,_ in terms) for i,j,x in terms):
            Z=plus(X,Y)
            stack.extend([(O,X,Z),(O,Z,Y)])
            stats["subdivisions"]+=1
            continue
        # Move both origins one step. Handle both removed half-lines.
        while min(map(min,A))<0 or A[0][0]<=0:
            line(A[0],O,Y,report,stats)
            line([r[0] for r in A],O,X,report,stats)
            A=[shift(r) for r in A]
            A=list(zip(*(shift(col) for col in zip(*A))))
            O=plus(plus(O,X),Y)
            stats["diagonal steps"]+=1
        stats["positive cones"]+=1


def exceptions(L,Y,tau):
    assert L>=0 and Y>=1 and tau and min(tau)>0
    assert tau==tuple(sorted(tau,reverse=True))
    e=sum(tau)
    N=L+Y+e
    D=2*(L+e)+Y
    assert D>=4
    K=4*N*N
    period=lcm(*range(1,N+1))
    mu=(L+e)**2+2*e+2*sum(comb(i,2) for i in tau)
    amin=2+L+len(tau)
    out=set()
    stats=Counter()

    def begin(a):
        R=a-L-e
        return 1+R*(R-1)//2+sum(comb(t,2) for t in tau)

    @lru_cache(maxsize=2048)
    def row(a):
        h=a-2-L
        b=a+Y
        size=a*b-h-e
        stop=size//2
        start=begin(a)
        assert size-2*start==D*a-mu
        low=tau[0]+1
        if stop<low:
            return low,[]
        if a-L<e:
            tail=tuple(t+1 for t in tau)+(1,)*(h-len(tau))
            result=[]
            for m in range(low,stop+1):
                lam=(size-m,m)+tail
                result.append(direct(b,a,lam)-direct(a,b,lam))
            return low,result
        lower=max(low,start) if a>=K else low
        s,t=(coefficients(n,f,h,tau) for n,f in ((a,b),(b,a)))
        assert len(s)==len(t)==stop+1
        return lower,[t[i]-s[i] for i in range(lower,stop+1)]

    for a in range(amin,3*K+mu+1):
        low,vals=row(a)
        for m,x in enumerate(vals,low):
            needs_positive=m>=begin(a)+L+1
            if (needs_positive and x<=0) or (not needs_positive and x!=0):
                out.add((a,m,x))
    last=(D-1)//2
    for strip in range(last+1):
        def index(pt):
            u,v=pt
            a=u+v
            if strip==last:
                a+=u+mu if D%2 else (mu+1)//2
            return a,begin(a)+strip*a+u

        def value(pt):
            a,m=index(pt)
            low,vals=row(a)
            assert a>=K and 0<=m-low<len(vals)
            return vals[m-low]

        def report(pt,x):
            a,m=index(pt)
            out.add((a,m,x))

        for r in range(K+period):
            for s in range(K+period):
                if max(r,s)<K:
                    continue
                O=(r,s)
                X=(period,0)
                Ydir=(0,period)
                if min(r,s)<K:
                    step=X if r>=K else Ydir
                    v=differences([value(plus(O,step,i)) for i in range(D)])
                    assert not v[-1]
                    if strip==0 and r<=L:
                        assert not any(v)
                    else:
                        line(v,O,step,report,stats)
                else:
                    check_quadrant(value,O,X,Ydir,D-1,report,stats)
    row.cache_clear()
    return sorted(out),dict(sorted(stats.items()))


def synthetic():
    # Force actual subdivision, then a shift. Compare with a bounded grid
    # for a positive definite quadratic with an explicit finite zero region.
    for f in (lambda p: (p[0]-p[1])**2+p[0]**2+p[1]**2-12,
              lambda p: (p[0]+p[1]-6)**2+p[1]-8):
        found=set()
        stats=Counter()
        check_quadrant(f,(0,0),(1,0),(0,1),3,lambda p,x:found.add((p,x)),stats)
        ref={((i,j),f((i,j))) for i in range(20) for j in range(20)
             if f((i,j))<=0}
        assert found==ref
        print("Control exceptions",len(found),dict(sorted(stats.items())))


if __name__=="__main__":
    import sys
    if len(sys.argv)>1:
        L,Y,*tau=map(int,sys.argv[1:])
        print(exceptions(L,Y,tuple(tau)))
    else:
        synthetic()
        for L,Y,tau in [(0,2,(1,)),(1,1,(1,)),(0,1,(2,)),(0,1,(2,1))]:
            values,stats=exceptions(L,Y,tau)
            print("L Y tau",L,Y,tau,"exceptions (a,m,T-S)",values,stats,flush=True)
            assert all(v>=0 for a,m,v in values)
