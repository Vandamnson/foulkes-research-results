"""Exact strip certificate for third part nine with either gap parity."""
from check_occupied_ternary import slicez
from check_newton_tail import G, P, B, val, plus, mul, neg, genuine
from newton_alt_eight import strip, aschar
from functools import cache
from check_diagonal_layers import envelope
from check_height_two import diffs, minper
from check_third_hook import project
from math import lcm, factorial
from collections import Counter
import sys

@cache
def layers(M):
    N=M+24
    A=[]
    for i in range(9):
        A.append(plus(val(9,N,i),*(neg(mul(P(N,i,j),p)) for j,p in enumerate(A))))
    return strip(A+[{}, {}, {}],N)


def gaussian(M):
    return mul({0:3},G(M+16,2))


@cache
def transfers():
    # Derive finite offsets once. Their validity is certified independently.
    M=26
    d=layers(M).copy()
    table={}
    for z in range(12,1,-1):
        if z==10:
            y=gaussian(M)
        else:
            v=d[z-1]
            profile=Counter({l:v.get(l-1,0)-v.get(l+1,0)
                             for l in range(1,max(v,default=-1)+2)})
            take=Counter()
            for l in range(max(profile,default=0),0,-1):
                if profile[l]>=0:
                    continue
                a=abs(l-z)+1
                t=-profile[l]
                take[a]+=t
                for j in range(abs(a-z)+1,a+z,2):
                    profile[j]+=t
            table[z]={a-(12-z)*M:t for a,t in take.items()}
            y=aschar(take)
        assert genuine(y)
        assert genuine(plus(d[z-1],mul(B(z),y)))
        d[z-2]=plus(d[z-2],neg(mul(B(M-z+1),y)))
    assert genuine(d[0])
    return table


def transfer(z,M):
    if z==10:
        return gaussian(M)
    return aschar({(12-z)*M+e:t for e,t in transfers()[z].items()})


@cache
def corrected(M):
    d=layers(M).copy()
    for z in range(12,1,-1):
        y=transfer(z,M)
        d[z-1]=plus(d[z-1],mul(B(z),y))
        d[z-2]=plus(d[z-2],neg(mul(B(M-z+1),y)))
    for z,f in enumerate(d,1):
        assert all((j-((12-z)*(M+1)+1))%2==0 for j in f)
    return d


def small(a,N):
    z=plus(slicez(N-a,a,9),neg(slicez(a,N-a,9)))
    return plus(z,aschar({a*(N-a)-9-2*r+1:1000 for r in range(9)}))


def family(z,m):
    return corrected(m)[z-1] if z>0 else small(-z,m+24)


def certify(z):
    c=12-z if z>0 else -z
    seq=[family(z,m)for m in range(26,26+c+2)]
    if not c:
        assert seq[0]==seq[1] and genuine(seq[0])
        return 'constant'
    data=project(c,seq)
    M=2+max(abs(i) for p in data.values() for i in p)
    D=max(c-2,0)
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
                assert exact(x,y)>=0,(z,i,l,k,h,r,x,y)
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
                        assert min(diffs(list(col)))>=0,(z,i,l,k,h,r,x,y,vx,vy)
                    count+=1
    return M,P,count



def finite():
    count=labels=0
    for N in range(8,50):
        for a in range(3,(N+1)//2):
            b=N-a
            if a*b<27:
                continue
            z=plus(slicez(b,a,9),neg(slicez(a,b,9)))
            for i in range((a*b-9)%2,a*b-26,2):
                assert z.get(i,0)>=z.get(i+2,0),(N,a,i)
                labels+=1
            count+=1
    print('Direct pairs below N=50',count,'labels',labels,flush=True)
    for N in (50,51):
        M=N-24
        for a in range(12,(N+1)//2):
            Q=lambda z:plus(G(M,a-12+z),neg(G(M,a-12-z)))
            Z=plus(*(mul(v,Q(i+1)) for i,v in enumerate(layers(M))))
            direct=plus(slicez(N-a,a,9),neg(slicez(a,N-a,9)))
            assert Z==direct
            total=plus(*(mul(v,Q(i+1)) for i,v in enumerate(corrected(M))))
            for z in range(2,13):
                T=plus(mul(B(M-z+1),Q(z-1)),neg(mul(B(z),Q(z))))
                assert genuine(T)
                total=plus(total,mul(T,transfer(z,M)))
            assert Z==total and genuine(Z)
    print('Both sample strip identities passed',flush=True)


def run(mode):
    if not __debug__:
        raise RuntimeError('Use assertions')
    if mode in ('all','strip'):
        print('Transfer offsets',transfers(),flush=True)
        for z in range(12,0,-1):
            print(z,certify(z),flush=True)
    if mode in ('all','small'):
        for z in range(-3,-12,-1):
            print(z,certify(z),flush=True)
    if mode in ('all','finite'):
        finite()
    assert mode in ('all','strip','small','finite')


if __name__=='__main__':
    run(sys.argv[1] if len(sys.argv)>1 else 'all')
