"""Randomized forward and inverse degree lists, with fixed seed.

Numerical profiles need not give positive Schur coefficients. Loads and
deletions are exact integers, including the stress tests at large degrees.
"""
from bisect import bisect_left
from collections import Counter
from itertools import accumulate
from random import Random
from counts import receivers
assert __debug__
rng=Random(12468)


def make_labels(a,total,n,blocked):
    # Keep each partial discrepancy <= a/20, never using floats.
    out=[]
    restricted=set(blocked)
    for step in range(1,n):
        u=step*total-n*sum(out)
        low=-((a*n-20*u)//(20*n))
        high=(a*n+20*u)//(20*n)
        assert 4*low>a and 4*high<=3*a
        hits=sum(low<=x<=high for x in restricted)
        if step==n-1:
            hits+=1+sum(low<=total-sum(out)-x<=high for x in restricted)
        assert 16*(high-low+1-hits)>=a
        for _ in range(100):
            x=rng.randint(low,high)
            if x in restricted:
                continue
            if step==n-1:
                y=total-sum(out)-x
                if y==x or y in restricted:
                    continue
            break
        else:
            raise AssertionError('could not select the next label')
        restricted.add(x)
        out.append(x)
    out.append(total-sum(out))
    assert len(set(out))==n and not set(out).intersection(blocked)
    assert 4*min(out)>a and 4*max(out)<=3*a
    return out


def allocate(T,R,blocks,Y):
    filled=[T]*(R//T)
    if R%T:
        filled.append(R%T)
    for block in blocks:
        if not filled or filled[-1]+block>T:
            filled.append(0)
        filled[-1]+=block
    assert len(filled)<=len(Y) and sum(filled)==sum(Y)
    filled+=[0]*(len(Y)-len(filled))
    x=sorted(filled,reverse=True)
    y=sorted(Y,reverse=True)
    assert all(p>=q for p,q in zip(accumulate(x),accumulate(y)))
    return sum(v>0 for v in filled)


def trial(a,g,J,alpha,holes,missing):
    T=4*a//5
    i=a+g
    h=a-J
    j=a-missing
    q=j-1-sum(alpha.values())
    assert i-h<=a//64 and 144*(i-h)**2<=a
    assert q>=2 and 0<=missing<=J
    assert len(holes)==g and len(set(holes))==g and T<min(holes)<=max(holes)<=i
    assert not set(alpha).intersection(holes)
    H=sorted(holes)
    shifted=Counter()
    blocks=[]
    for v,b in sorted(alpha.items(),reverse=True):
        k=bisect_left(H,v)
        shifted[v-k]+=b
        assert (v>T)==(v-k>T)
        blocks.extend([b]*k)
    assert len(alpha)==len(shifted)
    delta=sum(blocks)
    l=receivers(a,delta)
    assert 64*(sum(alpha.values())+l+1)<=a
    s=(i-j-1)//3
    e=i-j-2*s-l
    assert e>=0
    k=rng.randrange(j-h+3)
    low=Counter({1:k,2:q-k})
    if not k:
        del low[1]
    peaks=[]
    if s:
        N=((a//(16*s)-1)//2)//5
        peaks=[2*rng.randrange(N)+3 for _ in range(s)]
        if s>1:
            peaks[1]=peaks[0]
        # Some old low brackets occur at the inserted degrees.
        b=q//7
        low[peaks[0]]+=b
        low[2]-=b
    B=sum(v-1 for v in peaks)
    x,*Y=make_labels(a,j+l-B+delta,l+1,shifted)
    R=j+l-B-x
    assert x+R+B+2*s+e==i and R>0
    n=allocate(T,R,blocks,Y)
    beta=shifted+Counter([x]+Y)
    lowout=low+Counter(peaks)+Counter({1:s+e})
    assert sum(beta.values())+sum(lowout.values())==i
    assert sum(v*b for v,b in (beta+lowout).items())==(
        i+sum(v*b for v,b in (alpha+low).items()))

    # Reverse: H and the output determine the upper degrees before any
    # marks are given. Now supply j, x, all but the last Y and the peaks.
    oldhi={v:v for v in beta if v>T}
    for d in H:
        oldhi={v:w+(w>=d) for v,w in oldhi.items()}
    change=sum((w-v)*beta[v] for v,w in oldhi.items())
    size=receivers(a,change)
    assert change==delta and size==l
    last=j+size-sum(v-1 for v in peaks)+change-x-sum(Y[:-1])
    assert last==Y[-1]
    old=beta-Counter([x]+Y[:-1]+[last])
    assert Counter({oldhi.get(v,v):b for v,b in old.items()})==alpha
    assert lowout-Counter(peaks)-Counter({1:s+e})==low
    return l,n,s,len(blocks),delta


def main():
    cases=Counter()
    frequent=0
    for z in range(1,51):
        for _ in range(60):
            a=rng.randint(max(400,144*z*z),max(1000,180*z*z))
            g=rng.randint(1,z)
            J=z-g
            T=4*a//5
            H=set(rng.sample(range(T+1,a+g+1),g))
            count=rng.randint(0,15)
            A=Counter()
            for k in range(count):
                v=rng.randint(a//4+1,a+g)
                if v not in H and 64*(sum(A.values())+g+6)<=a:
                    A[v]+=rng.randint(1,5)
            args=trial(a,g,J,A,H,rng.randrange(J+1))
            cases[args[0]]+=1
            frequent+=args[-1]>args[-2]
    print('random trials by l',dict(sorted(cases.items())),'moving equal degrees',frequent)
    # The largest degree occurs many times, and all the deletions are
    # below it. The transferee list must then be rebalanced.
    for g in [50,100,200,500,1000,2000]:
        a=144*g*g
        T=4*a//5
        A=Counter({a+g:a//256, T+g+2:a//2000, a//2:3})
        H=set(range(T+1,T+1+g))
        l,n,s,blocks,delta=trial(a,g,0,A,H,0)
        assert l>=2 and n>=1
        print('gap',g,'receivers',l,'initial nonempty',n,
              'pairs',s,'blocks',blocks,'letters moved',delta)

if __name__=='__main__':
    main()
