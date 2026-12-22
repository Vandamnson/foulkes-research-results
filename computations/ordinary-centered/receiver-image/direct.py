"""Test highest vectors against the full labelled transfer matrix at one weight."""
from itertools import permutations,product
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plane-transfer'))
from ranks import derivative,rank,powers,subtract,prime
assert __debug__

def inputs(w,m,d,h,L=()):
    if not m:
        assert sum(w)==h
        yield L+(w,)
        return
    for x in powers(len(w),d):
        rem=subtract(w,x)
        if min(rem)>=0:yield from inputs(rem,m-1,d,h,L+(x,))

def transfer(M):
    ans=Counter()
    for A in product(*(derivative(x) for x in M[:-1])):
        v=M[-1]
        k=1
        slots=[]
        for u,x,c in A:
            slots.append(x)
            v=tuple(i+j for i,j in zip(v,u))
            k*=c
        ans[tuple(slots)+(v,)]+=k
    return ans

def target(m,d,h,k):
    n=m+1
    M=[(0,)*n]*m+[(h+m-k,)+(0,)*m]
    state={tuple(M):1}
    for length in [m]*(d-1-k)+[n]*k:
        new=Counter()
        for p in permutations(range(length)):
            s=(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
            for slots,c in state.items():
                T=list(slots)
                for i,j in enumerate(p):
                    T[i]=tuple(a+(b==j) for b,a in enumerate(T[i]))
                new[tuple(T)]+=s*c
        state={t:c for t,c in new.items() if c}
    return state

def check(m,d,h):
    found=[]
    size=0
    for k in range(min(d-1,h+m)+1):
        y=target(m,d,h,k)
        w=(d-1+h+m-k,)+(d-1,)*(m-1)+(k,)
        assert all(tuple(map(sum,zip(*t)))==w for t in y)
        cols=[transfer(M) for M in inputs(w,m,d,h)]
        before=rank(cols)
        size+=len(cols)
        if rank(cols+[y])==before: found.append(k)
    expected=[k for k in range(min(h,d-1)+1)
              if h>=d-1 or (h==d-2 and (d-k)%2==0)]
    print('donors',m,'degree',d,'receiver',h,'total columns',size,
          'indices in image mod',prime,found,flush=True)
    assert found==expected
if __name__=='__main__':
    for m,maxd in ((2,8),(3,3),(4,2)):
        for d in range(1,maxd+1):
            for h in range(d+1):
                check(m,d,h)
