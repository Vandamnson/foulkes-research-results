"""Integer tests of the reserved-difference subdivision in Comparison, Section 4."""
from math import isqrt
from random import Random
from collections import Counter
assert __debug__


def split(a,b,top,beta,K=420):
    v=beta[0] if beta else 0
    R=len(top)
    E=sum(beta)+R*v
    g=[x-y for x,y in zip(top,top[1:]+[v])]
    j=g.index(max(g))+1
    u=j*((K*a+j-1)//j)
    t=b//u
    assert t>=2 and t<=a
    block_sizes=[u]*(t-1)+[b-(t-1)*u]
    residual=g[:]
    rowsums=[0]*R
    for l,n in enumerate(block_sizes,1):
        assert K*a<=n<=(2*K+1)*a
        v0=v if l==t else 0
        if l<t:
            gaps=[j*((n*(x-min(x//2,a*a)))//(b*j)) for x in g]
        else:
            gaps=residual[:]
        gaps[j-1]=0
        s=n*a-sum(i*z for i,z in enumerate(gaps,1))-int(l==t)*E
        assert s%j==0
        gaps[j-1]=s//j
        assert 2*b*gaps[j-1]>=n*g[j-1] and min(gaps)>=0
        residual=[x-y for x,y in zip(residual,gaps)]
        assert min(residual)>=0
        gamma=[sum(gaps[i:])+v0 for i in range(R)]
        rowsums=[x+y for x,y in zip(rowsums,gamma)]
        assert gamma==sorted(gamma,reverse=True) and gamma[-1]>=v0
        assert sum(gamma)+int(l==t)*sum(beta)==n*a
        assert all(3*b*x>=n*y for x,y in zip(gamma[:3],top[:3]))
        if l==t:
            assert all(3*x>=min(y,a*a) for x,y in zip(gamma[:4],top[:4]))
            assert gaps[j-1]>=a*a
            assert all(gaps[i]>=min(g[i]//2,a*a) for i in range(R) if i!=j-1)
    assert sum(block_sizes)==b and rowsums==top and not any(residual)
    return t,j


def main():
    rng=Random(90210)
    by_gap=Counter()
    cases=pieces=tied=short=middle=empty=0
    for a in (1071,1700,3577,8192):
        for i in range(270):
            b=rng.randrange(841*a,a*a)
            # beta represented in full, but appended only to the last block.
            beta=[a//2]*(a-3) if i%4 else []
            if i%5==0: beta=[a,2,1]
            free=a*b-sum(beta)
            # Include both sides of each truncation. For small final gaps
            # some rows can fall well below the asymptotic third-row scale.
            k=[isqrt(a*a*a)*3, a*a//2, a*a, a*a+1,
               b*isqrt(a), free//9, free//4][i%7]
            if i%3==0: top=[free-2*k,k,k]
            if i%3==1: top=[(free-k+1)//2,(free-k)//2,k]
            if i%3==2: top=[free//3+int(p<free%3) for p in range(3)]
            assert 4*top[0]>=a*b and top==sorted(top,reverse=True)
            t,j=split(a,b,top,beta)
            by_gap[j]+=1
            cases+=1
            pieces+=t
            tied+=int(len(set(top))<3)
            short+=int(top[1]<=a*a)
            middle+=int(top[2]<=a*a<top[1])
            empty+=int(not beta)
            W=top[1]*top[2]
            V=min(top[1],a*a)*min(top[2],a*a)
            assert V>a**3 and W*a**15<=V**6
    print('Labels:',cases,'blocks:',pieces,'largest gap frequencies:',sorted(by_gap.items()))
    print('Tied tops:',tied,'both smaller rows <= a^2:',short,'one <= a^2:',middle)
    print('Empty tails:',empty,'nonempty tails:',cases-empty)
    assert len(by_gap)==3 and short and middle


def deeper():
    rng=Random(43723)
    count=blocks=small=0
    by_gap=Counter()
    for R in range(4,9):
        for i in range(96):
            a=5400+100*(i%7)
            b=rng.randrange(3361*a,a*a)
            h=1+i%R
            v=isqrt(a**3)
            beta=[v]+[a//3]*(a-R-1)
            low=[(3+int(i%4))*v if j==4 else v for j in range(h+1,R+1)]
            for u in range(max(0,3-h)):
                low[u]=3*b*isqrt(a)
            s=a*b-sum(low)-sum(beta)
            top=[s//h+int(j<s%h) for j in range(h)]+low
            assert top==sorted(top,reverse=True) and top[-1]>=v
            t,j=split(a,b,top,beta,1680)
            by_gap[j]+=1
            count+=1
            blocks+=t
            small+=int(top[3]<b*isqrt(a))
    assert len(by_gap)==8 and small
    print('Deeper labels:',count,'blocks:',blocks,'fourth rows below b sqrt(a):',small)
    print('Deeper largest gaps:',sorted(by_gap.items()))


if __name__=='__main__':
    main()
    deeper()
