"""Construct subsets and contraction certificates at the large multiplicities."""
from collections import Counter
from math import comb
from random import Random
rng=Random(196)
branches=Counter()


def mixed(u,v): return u[0]*v[1]!=u[1]*v[0]


def subset(cols):
    a=sum(d for d,h in cols)
    N=len(cols)
    M=max(d for d,h in cols)
    assert a%2 and a==sum(h for d,h in cols) and N>=256*M and M==(a-1)//N+1
    assert max(map(sum,cols))<=a
    big=sorted((u for u in cols if sum(u)>4*M),key=sum)
    small=[u for u in cols if sum(u)<=4*M]
    picked=[]
    W=sum(map(sum,big))
    if len(big)>1 or (big and 6*W<=5*a):
        branches['several' if len(big)>1 else 'one moderate']+=1
        B=0
        for u in big:
            picked.append(u)
            B+=sum(u)
            if B>=W-a: break
        assert 6*B<=5*a
        picked.append(small.pop(next(i for i,(d,h) in enumerate(small) if d>h)))
    else:
        branches['one dominant' if big else 'none']+=1
        x=small.pop()
        picked.append(x)
        pos=next((i for i,y in enumerate(small) if mixed(x,y)),None)
        if pos is not None:picked.append(small.pop(pos))
    val=sum(map(sum,picked))
    while val<a:
        u=small.pop()
        val+=sum(u)
        picked.append(u)
    if val==a:
        branches['exact']+=1
        return [],0
    if val==a+1 and all(not mixed(picked[0],y) for y in picked):
        branches['extra']+=1
        u=small.pop()
        val+=sum(u)
        picked.append(u)
    assert len(picked)>=val-a+2
    return picked,val-a


def step(seq,i,j,k):
    (d,h),(e,g)=seq[i],seq[j]
    if k==1: z=d*g-e*h
    else: z=comb(d,2)*g*(g-1)-2*d*h*e*g+comb(e,2)*h*(h-1)
    if not z: return None
    R=seq.copy()
    R.pop(j); R.pop(i)
    if d+h+e+g>2*k:R.append((d+e-k,h+g-k))
    return R


def certificate(cols):
    picked,c=subset(cols)
    if not c: return
    # At each stage search for a valid reduction on representatives of ratios.
    rest=Counter(cols)-Counter(picked)
    steps=c
    while c:
        seq=sorted(picked)
        choices=[]
        for i,r in enumerate(seq):
            if not i or r!=seq[i-1] or len(choices)<2:choices.append(i)
            if len(choices)>=8:break
        choices+=list(range(max(0,len(seq)-3),len(seq)))
        choices=sorted(set(choices))
        for k in (1,2):
            if k>c:continue
            for i in choices:
                for j in choices:
                    if j<=i:continue
                    R=step(seq,i,j,k)
                    if R and len(R)>=c-k+2 and (k==c or any(mixed(R[0],y) for y in R[1:])):break
                else: continue
                break
            else:continue
            break
        else:raise AssertionError((steps,c,len(picked)))
        c-=k
        picked=R
    d,h=map(sum,zip(*picked))
    e,g=map(sum,zip(*rest.elements()))
    assert d==g and e==h


if __name__=='__main__':
    count=0
    for M in (3,5,7,9,11,15):
        N=257*(M+1)+1
        a=M*N
        tests=[[a-N+1]+[1]*(N-1),[a-M-1, M+1]+[0]*(N-2),
               [a//2,a-a//2]+[0]*(N-2),[M+1,M-1]+[M]*(N-2)]
        for _ in range(6):
            h=[0]*N
            for j in range(a):h[rng.randrange(N)]+=1
            tests.append(h)
        for h in tests:
            cols=[(M,v) for v in h]
            rng.shuffle(cols)
            certificate(cols)
            count+=1
        print('M N a',M,N,a,'profiles',len(tests))
    print('total',count,'branches',sorted(branches.items()))
    assert branches['extra']
