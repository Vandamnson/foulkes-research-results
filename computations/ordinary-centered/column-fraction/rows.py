"""Individual coefficients from the mixed cycles, and direct alternation in small size."""
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"relative-gap"))
from mixed_check import coefficients, direct
from certificate import certify, divide
assert __debug__


def edge_series(a,b,h,tau,limit):
    e = sum(tau)
    L = a-h-2
    Y = b-a
    hooks = [v-j+sum(t>j for t in tau[i+1:])
             for i,v in enumerate(tau) for j in range(v)]
    hooks.remove(1)

    def part(i,j):
        p = [1]+[0]*limit
        for length in hooks+list(range(1,i+1))+list(range(1,j+1)):
            if length<=limit:
                divide(p,length)
        return p

    return [u-v for u,v in zip(part(L+e,L+Y),part(L,L+Y+e))]


def check(a,b,h,tau,cap=None):
    e = sum(tau)
    start = 1+comb(h+2-e,2)+sum(comb(v,2) for v in tau)
    first = start+a-h-1
    stop = (a*b-h-e)//2
    end = min(stop,first+cap) if cap else stop
    s,t = (coefficients(n,f,h,tau,end) for n,f in ((a,b),(b,a)))
    assert len(t)==len(s)==end+1
    diff = [v-u for u,v in zip(s,t)]
    assert not any(diff[tau[0]+1:first]) and diff[first]==1
    assert min(diff[first:])>=1
    M,F,E = certify(a,b,h,tau,end-start)
    j0 = start+M
    main = edge_series(a,b,h,tau,end-start)
    assert main[first-start]==1
    assert all(v==main[m-start] for m,v in enumerate(diff)
               if start<=m<j0+h-4*e)
    assert all(abs(diff[m]-main[m-start])<=E[m-j0]
               and main[m-start]>=F[m-j0] for m in range(j0,end+1))
    print("a b h tau",a,b,h,tau,"first",first,"end",end,
          "full" if end==stop else "partial","end difference",diff[-1],flush=True)
    return end-tau[0]


def small():
    count=0
    for a,b,h in [(4,5,2),(5,6,3),(6,7,4),(7,8,5)]:
        for tau in [(1,),(2,),(1,1),(2,1)]:
            for n,f in ((a,b),(b,a)):
                tail=tuple(v+1 for v in tau)+(1,)*(h-len(tau))
                row=coefficients(n,f,h,tau)
                for m in range(tail[0],len(row)):
                    lam=(a*b-m-sum(tail),m)+tail
                    assert row[m]==direct(n,f,lam)
                    count+=1
    print("Individual coefficients against ordinary alternation",count,flush=True)


if __name__=="__main__":
    small()
    total=0
    for a,b,h,tau in [(25,26,17,(2,1)),(30,31,26,(1,1,1,1)),
                       (32,34,24,(2,2)),(34,35,22,(3,1)),
                       (37,38,25,(2,2,1)),(48,49,22,(2,1)),
                       (64,65,52,(3,1)),(100,101,98,(2,1)),
                       (100,101,80,(2,1)),(100,101,50,(2,1))]:
        total+=check(a,b,h,tau)
    print("Complete-row differences",total)
    check(200,201,110,(2,1),167)
    check(500,501,250,(2,2),561)
