"""Third part ten, exact grids for small a and the even ambient strip."""
from functools import cache
from math import lcm, factorial
from check_occupied_ternary import slicez
from check_newton_tail import plus,neg,mul,B,genuine
from newton_alt_eight import aschar
from check_diagonal_layers import envelope
from check_height_two import diffs, minper
from check_third_hook import project


def grids(c,seq,tag,even=False,residues=False):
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
    step=P if residues else 2
    for u,p in data.items():
        a=(c-u)//2
        lim=max(2*M+periods[u]*(D+1),M+4*c*(M+2*D+5))
        if residues: lim=max(lim,M+4*c*(M+P*(D+1)+5))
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
                if not even or (i*x+k*y)%2==0:
                    assert exact(x,y)>=0,(tag,i,l,k,h,r,x,y,exact(x,y))
        for vx,vy in [(1,0),(0,1),(1,1)]:
            X=range(cut,cut+step) if vx else range(cut)
            Y=range(cut,cut+step) if vy else range(cut)
            active={u for u in data if (u*i-l)*vx or (u*k-h)*vy}
            def mu(x,y):
                total=0
                for u,(v,_) in tabs.items():
                    t=M-r+(u*i-l)*x+(u*k-h)*y
                    if t<0:
                        continue
                    if not residues and u in active:
                        total+=approx(u,t)
                    else:
                        total+=scale*v[t]
                return total
            for x in X:
                for y in Y:
                    if even and (i*x+k*y)%2:
                        continue
                    table=[list(diffs([mu(x+step*ix,y+step*iy)
                                      for ix in range(1+D*vx)]))
                           for iy in range(1+D*vy)]
                    for col in zip(*table):
                        assert min(diffs(list(col)))>=0,(tag,i,l,k,h,r,x,y,vx,vy,col)
                    count+=1
    return M,P,count




N0=36

def small(a,N):
    v=plus(slicez(N-a,a,10),neg(slicez(a,N-a,10)))
    return plus(v,aschar({a*(N-a)-10-2*r+1:5000 for r in range(10)}))


def run():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for a in range(3,13):
        rows=[small(a,N) for N in range(N0,N0+a+2)]
        print('a',a,'N >=',N0,grids(a,rows,a),flush=True)

if __name__=='__main__':
    run()
