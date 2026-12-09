"""Ordinary Foulkes at (L,r,3,1^(j-1)).  All arithmetic is over Z."""
from collections import Counter
from functools import cache
from math import gcd, lcm
import sys
from check_three_height_one import (G, bracket as b, direct, extract, genuine,
                                    mul, neg, plus)
from check_height_two import shift, div, diffs, runs, minper


def divide(p,q):
    return div(shift(p,-min(q)),shift(q,-min(q))) if p else {}


def diff(a,z,i,c):
    return plus(mul(G(a+z-i,a),G(a+c,i)),neg(mul(G(a+z-i,z),G(z+c,i))))


def coeff(j,i):
    if i==0:
        return {},{},{}
    if i==j+2:
        return {},{},G(j+1,2)
    sign=b(-1 if (j-i)%2 else 1)
    return (mul(sign,plus(mul(b(-2),b(j+2-i)),mul(b(3),b(j+1-i)))),
            mul(sign,b(-2),b(j-2)),mul(sign,b(j+i-3)))


@cache
def parts(s,t,j):
    # H0 + R in Section 3.  Divisions have monic Laurent denominators.
    a,z,d,L=j+s,j+t,t-s,s+t
    N=j+L-2
    delta=plus(G(L-2,s),neg(G(L-2,s-2)))
    half=divide(mul(b(d-1),b(j+1),G(N,j-1),delta),b(2))
    assert half is not None
    main=plus(mul(b(d),b(s-2),G(N,s),G(z-1,j-1)),half)
    if j==1:
        return main,{}
    Bs=neg(diff(a-1,z-1,j-1,-1))
    res=divide(mul(Bs,plus(mul(plus({d:1},{-d:1}),b(j),b(a),b(z)),
                         mul(b(a-1),b(s)),mul(b(z),b(t-1)))),mul(b(a),b(z)))
    assert res is not None
    return main,res


def finite(amax,bmax):
    count=Counter()
    for m in range(3,bmax+1):
        rows=direct(m,(amax,2,1))
        for j in range(1,min(m,amax)-1):
            for i in range(j+3):
                want=plus(*(mul(p,G(m+c,i)) for c,p in enumerate(coeff(j,i))))
                assert extract(rows,(j,1,1),i)==want,(m,j,i)
                count['direct nonempty-slot identities']+=1
    for a in range(3,amax+1):
        for z in range(a+1,bmax+1):
            for j in range(1,a-1):
                h,r=parts(a-j,z-j,j)
                raw=plus(*(mul(p,diff(a,z,i,c)) for i in range(1,j+3)
                           for c,p in enumerate(coeff(j,i)) if c and p))
                assert raw==plus(h,r),(a,z,j)
                assert h==plus(mul(G(j+1,2),diff(a,z,j+2,2)),
                                neg(mul(b(2),b(j),diff(a,z,j+1,1))))
                assert genuine(h) and genuine(r),(a,z,j)
                s,t,d=a-j,z-j,z-a
                L,N=s+t,a+z-j-2
                B=neg(diff(a-1,z-1,j-1,-1))
                Bp=neg(diff(a-1,z-1,j,-1))
                delta=plus(G(L-2,s),neg(G(L-2,s-2)))
                assert plus(B,Bp)==diff(a-1,z-1,j,1)==mul(G(N,j-1),delta)
                kernel=plus(*(mul(b((-1)**u*(u-1)),
                                  plus(G(L,t-u),neg(G(L,s-u))),
                                  G(L-2+j-u,j-u)) for u in range(2,j+1)))
                assert r==plus(kernel,mul(plus({d:1},{-d:1}),b(j),B))
                X=mul(b(d),b(s-2),G(N,s),G(z-1,j-1))
                Y0=mul(G(d+1,2),G(N,j-2),G(L,s))
                assert raw==plus(X,Y0,mul(b(j+d),B),mul(b(d-j),Bp),kernel)
                if d%2==0:
                    assert all(genuine(p) for p in (B,Bp,kernel))
                    count['even-gap kernel and boundary checks']+=1
                if 2<=j<d and s>=3:
                    bound=mul(b(d-j),G(N,t-1),G(a-2,j-2))
                    assert genuine(plus(X,neg(bound)))
                    if j>=3 and s>=4:
                        assert genuine(plus(X,neg(bound),neg(mul(b(t-3),G(N,s),G(z-1,j-1)))))
                    count['alternate diagonal comparisons']+=1
                if a==j+2 and z==a+1:
                    assert raw==mul(b(j-1),b(j+4),G(j+2,3))
                count['complete character comparisons']+=1
                count['ordinary gaps']+=(a*z-j-2)//2-2
    print('a <=',amax,'b <=',bmax,dict(count),flush=True)


def project(c,seq):
    for u in range(-c,c+1,2):
        seq=[seq[0]]+[plus(p,neg(shift(prev,u))) for p,prev in zip(seq[1:],seq)]
    assert seq[-1]=={}
    out={}
    for a in range(c+1):
        u=c-2*a
        p=plus(*(shift(v,-u*i-a*(a+1)) for i,v in enumerate(seq)))
        if p:
            out[u]=neg(p) if a%2 else p
    return out


def certify(s,t,c,seq):
    data=project(c,seq)
    M=2+max(abs(i) for p in data.values() for i in p)
    D=c-2
    periods={u:minper(c,u,p) for u,p in data.items()}
    P=lcm(*periods.values())
    lim=2*c*(M+2*P*(D+1))+M
    tabs={}
    for u,p in data.items():
        a=(c-u)//2
        v=[p.get(M-i,0) for i in range(M+lim+1)]
        den=list(range(1,a+1))+list(range(1,c-a+1))
        den.remove(1)
        for d in den:
            for i in range(2*d,len(v)):
                v[i]+=v[i-2*d]
        tabs[u]=v
    def mu(n,w):
        return sum(v[k] for u,v in tabs.items() if (k:=M+u*n-w)>=0)
    def progression(i,k):
        period=lcm(*(h//gcd(h,u*i-k) for u,h in periods.items()))
        return runs(M,period,D)
    rays=sorted(set([0]+list(range(c,-1,-2))))
    sectors=[(1,l,1,h,r) for l,h in zip(rays,rays[1:]) for r in range(h-l)]
    sectors.append((1,c,0,1,0))
    count=0
    for i,l,k,h,r in sectors:
        X,Y=progression(i,l),progression(k,h)
        for xs in X:
            for ys in Y:
                table=[list(diffs([mu(i*x+k*y,l*x+h*y+r) for x in xs])) for y in ys]
                for col in zip(*table):
                    assert min(diffs(list(col)))>=0,(s,t,i,l,k,h,r,xs,ys)
                count+=1
    print(s,t,'M =',M,'grids =',count,flush=True)


def run(amax=13,bmax=18,tmax=5):
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    finite(amax,bmax)
    for t in range(3,tmax+1):
        for s in range(2,t):
            c=s+t
            certify('s,t =',(s,t),c,[plus(*parts(s,t,j)) for j in range(1,c+3)])
    for j in (2,3,4):
        c=j+2
        seq=[]
        for d in range(j+1,j+1+c+2):
            N=d+j+2
            seq.append(plus(mul(G(j+1,2),G(N,j),G(d,2)),
                            neg(mul(b(d-j),G(N,j+1),G(j,2)))))
        certify('s = 2, j =',j,c,seq)


if __name__=='__main__':
    run(*map(int,sys.argv[1:]))
