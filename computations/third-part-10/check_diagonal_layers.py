"""Diagonal heights j,j,2.  Exact univariate residue bounds on each cone."""
from functools import cache
from math import factorial, lcm
from check_height_two import G, b, coefficients, plus, mul, neg, genuine, minper, diffs
from check_third_hook import project, diff
import sys


@cache
def layers(n,L):
    j,N=n-2,n+L
    def C(k):
        return plus({k:1},{-k:1})
    @cache
    def T(h,z):
        if z<=0:
            return {}
        return plus(*(mul(x,G(c,z),G(N-h+c-z,n+h-z))
                      for c,x in coefficients(j,j,n+h).items()))
    @cache
    def W(z):
        if z<=0:
            return {}
        return plus(T(0,z-1),T(0,z+1),mul(C(L-1),T(0,z)),T(1,z))
    def V(z):
        return plus(W(z-1),W(z+1),mul(C(L-3),W(z)),T(2,z))
    return [V(z) for z in range(1,n+1)]


@cache
def grouped(n,L):
    v=layers(n,L).copy()
    m=n*L+n*n-2*n-4
    bad={2:plus(b(m+1),b(m-1)),3:b(m-L-2)}
    if n==5:
        bad[4]=b(m-2*L-7)
    for z,p in bad.items():
        v[z-1]=plus(v[z-1],p)
        v[0]=plus(v[0],neg(mul(p,G(L-4,z-1))))
    return v


def envelope(vals,period,start,D,P):
    # Coefficients in m-start, multiplied by factorial(D)*P**D.
    scale=factorial(D)*P**D
    lower=[None,None]
    for r in range(period):
        y=[vals[start+r+i*period] for i in range(D+1)]
        poly=[0]*(D+1)
        basis=[1]
        for k,delta in enumerate(diffs(y)):
            mult=delta*(scale//(factorial(k)*period**k))
            for i,z in enumerate(basis):
                poly[i]+=z*mult
            v=-r-k*period
            basis=[a+v*b0 for a,b0 in zip([0]+basis,basis+[0])]
        key=(start+r)%2
        old=lower[key]
        lower[key]=poly if old is None else list(map(min,old,poly))
    return lower


def certify(n,z):
    c=n+2-z
    seq=[grouped(n,L)[z-1] for L in range(6,6+c+2)]
    data=project(c,seq)
    M=2+max(abs(i) for p in data.values() for i in p)
    D=c-2
    periods={u:minper(c,u,p) for u,p in data.items()}
    P=lcm(*periods.values())
    scale=factorial(D)*P**D
    tabs={}
    for u,p in data.items():
        a=(c-u)//2
        lim=max(2*M+periods[u]*(D+1),M+4*c*(M+2*D+5))
        v=[p.get(M-i,0) for i in range(lim+1)]
        den=list(range(1,a+1))+list(range(1,c-a+1))
        den.remove(1)
        for d in den:
            for i in range(2*d,len(v)):
                v[i]+=v[i-2*d]
        low=envelope(v,periods[u],2*M,D,P)
        tabs[u]=(v,low)
    count=0
    rays=sorted(set([0]+list(range(c,-1,-2))))
    sectors=[(1,l,1,h,r) for l,h in zip(rays,rays[1:]) for r in range(h-l)]
    sectors.append((1,c,0,1,0))
    @cache
    def approx(u,k):
        assert k>=2*M
        result=0
        for a in reversed(tabs[u][1][k%2]):
            result=result*(k-2*M)+a
        return result
    # Fully finite boxes, one infinite coordinate, or both.
    cut=M+2
    for i,l,k,h,r in sectors:
        def exact(x,y):
            return sum(v[t] for u,(v,_) in tabs.items()
                       if (t:=M-r+(u*i-l)*x+(u*k-h)*y)>=0)
        for x in range(cut):
            for y in range(cut):
                assert exact(x,y)>=0,(n,z,i,l,k,h,r,x,y)
        for vx,vy in [(1,0),(0,1),(1,1)]:
            X=range(cut,cut+2) if vx else range(cut)
            Y=range(cut,cut+2) if vy else range(cut)
            active={u for u in data if (u*i-l)*vx or (u*k-h)*vy}
            def mu(x,y):
                total=0
                for u,(v,_) in tabs.items():
                    t=M-r+(u*i-l)*x+(u*k-h)*y
                    if t<0:
                        continue
                    if u in active:
                        total+=approx(u,t)
                    else:
                        total+=scale*v[t]
                return total
            for x in X:
                for y in Y:
                    table=[list(diffs([mu(x+2*ix,y+2*iy)
                                      for ix in range(1+D*vx)]))
                           for iy in range(1+D*vy)]
                    for col in zip(*table):
                        assert min(diffs(list(col)))>=0,(n,z,i,l,k,h,r,x,y,vx,vy)
                    count+=1
    return M,P,count


def run(limit=6):
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    for j in range(3,limit+1):
        n=j+2
        for h in range(3):
            assert max(coefficients(j,j,n+h))==j+h
        for L in range(4,14,2):
            assert all(map(genuine,grouped(n,L)))
            for s in range(1,L//2):
                t=L-s
                full=plus(*(mul(p,diff(n+s,n+t,n+h,c)) for h in range(3)
                            for c,p in coefficients(j,j,n+h).items()))
                rhs=plus(*(mul(p,plus(G(L-4,t-2-k),neg(G(L-4,s-2-k))))
                           for k,p in enumerate(layers(n,L),1)))
                assert full==rhs,(j,L,s)
        for z in range(1,n+1):
            print('j,z',j,z,'M,period,grids',certify(n,z),flush=True)


if __name__=='__main__':
    run(*map(int,sys.argv[1:]))
