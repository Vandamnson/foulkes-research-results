"""Direct two-product extraction, reversed crossing expansions and cycle traces."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ternary-edge'))
from finite import reference
assert __debug__


@cache
def choose(c,j,v,i,distinct,exclude):
    # Newton recursion over the triangular alphabet, with or without its unit.
    if min(j,v,i)<0 or v+i>j*c or (exclude and v+i<j):
        return 0
    if not j:
        return 1
    if distinct and (c+1)*(c+2)//2<j:
        return 0
    val = 0
    for l in range(1,j+1):
        sign = -1 if distinct and l%2==0 else 1
        for x in range(min(c,v//l)+1):
            for y in range(int(exclude and x==0),min(c-x,i//l)+1):
                val += sign*choose(c,j-l,v-l*x,i-l*y,distinct,exclude)
    assert val>=0 and val%j==0
    return val//j


@cache
def raw(c,s,t,M,Q,gain):
    if min(s,t,M,Q)<0:
        return 0
    return sum(choose(c-1,s,M-v,Q-i,True,False)*choose(c,t,v,i,False,gain)
               for v in range(min(t*c,M)+1) for i in range(min(t*c-v,Q)+1))


@cache
def crossed(N,h,M,Q,reverse):
    # Powers j0,jx,ju of y/z. Expand the first 'reverse' factors at infinity.
    # -N <= j0+jx+ju <= h. Remaining forward exponents are bounded by M+1,Q.
    terms = Counter()
    for dx,du,d in ((0,0,1),(1,0,-1),(-1,1,-1),(1,1,1),(-1,2,1),(0,2,-1)):
        if Q<du and reverse<3:
            continue
        for r in range(-N,h+1):
            if not reverse and r<0:
                continue
            X = range(-N-Q,0) if reverse>=2 else range(M-dx+1)
            Y = range(-N,0) if reverse>=3 else range(Q-du+1)
            for jx in X:
                for ju in Y:
                    j0 = r-jx-ju
                    if (j0<0)!=(reverse>=1):
                        continue
                    terms[N+r,h-r,M-dx-jx,Q-du-ju] += d*(-1 if (r+reverse)%2 else 1)
    return [(p,v) for p,v in terms.items() if v]


def value(n,c,N,M,Q,gain=False,reverse=0):
    return sum(v*raw(c,*p,gain) for p,v in crossed(N,n-N,M,Q,reverse))


def oracle(n,c,N,M,Q):
    tail = (M+1,Q+1)+(1,)*(N-3)
    A = n*c-sum(tail)
    assert A>=M+1>=Q+1
    return reference((A,)+tail,n,c)


def main():
    total = Counter()
    for n,c,d in ((4,4,1),(5,5,2),(6,6,1),(7,6,2),(8,7,1),(9,8,2)):
        seen = Counter()
        for N in range(3,n+1):
            for Q in range(0,min(6,12-N)):
                for M in range(Q,min((n*c-N-Q)//2,18)+1):
                    base = oracle(n,c,N,M,Q)
                    gain = oracle(n+1,c,N,M,Q)-base
                    loss = oracle(n,c+d,N,M,Q)-base
                    assert base==value(n,c,N,M,Q)
                    assert gain==value(n+1,c,N,M,Q,True)>=0
                    assert loss==value(n,c+d,N,M,Q)-base
                    seen['steps'] += 1
                    seen['positive-gain'] += gain>0
                    seen['nonzero-change'] += loss!=0
                    seen['gain-less-than-change'] += gain<loss
                    if (M+Q)%4==0 and Q>=1:
                        for reverse in (1,2,3):
                            assert base==value(n,c,N,M,Q,False,reverse)
                            assert gain==value(n+1,c,N,M,Q,True,reverse), (n,c,N,M,Q,gain,reverse,value(n+1,c,N,M,Q,True,reverse))
                            assert loss==value(n,c+d,N,M,Q,False,reverse)-base
                            seen['reversed-identities'] += 3
                            seen['nonzero-reversed'] += (base>0)+(gain>0)+(loss!=0)
        total.update(seen)
        print(n,c,d,seen['steps'],seen['positive-gain'],seen['reversed-identities'])
        raw.cache_clear()
        choose.cache_clear()
    for name,num in sorted(total.items()):
        print(name,num)
    assert min(total[x] for x in ('nonzero-reversed','positive-gain','nonzero-change'))>0


if __name__=='__main__':
    main()
