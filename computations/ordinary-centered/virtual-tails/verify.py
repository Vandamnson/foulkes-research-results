"""Check exact comparison, the retained source factor, and the top-row splitting."""
from itertools import combinations
from math import comb,prod
from fractions import Fraction as Q
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import direct
from cycle import part
assert __debug__


def dim(x,n):
    p=list(x)+[0]*(n-len(x))
    assert len(p)==n
    return prod(1+Q(p[i]-p[j],j-i) for i,j in combinations(range(n),2))


def finite():
    labels=pos=full=even=odd=strict=zeros=0
    for a,b in [(4,5),(4,6),(4,7),(5,6)]:
        for x in part(a*b,a*b):
            if not 4<=len(x)<=a: continue
            S=direct(a,b,x)
            T=direct(b,a,x)
            assert 0<=S<=T
            assert S<=comb(b+2,2)**a*dim(x[3:],a)
            labels+=1
            full+=int(len(x)==a)
            pos+=int(S>0)
            strict+=int(S<T)
            zeros+=int(T==0)
            for c in range(x[3],min(a-1,x[2]-1)+1):
                beta=tuple(c-y for y in reversed(x[3:]+(0,)*(a-len(x))))
                assert dim((c,)*(b-a)+beta,b-3)>=dim(beta,a-3)
                even+=int(c%2==0)
                odd+=int(c%2==1)
    print('Exact comparisons and source bounds:',labels,'full height:',full)
    print('Positive sources:',pos,'strict gains:',strict,'zero targets:',zeros)
    print('Rank extension checks for base lengths:',even,'even and',odd,'odd')


def allocation():
    gen=Random(81718)
    labels=total=ties=full=0
    for a in [144,300,650,1090]:
        for r in range(3,10):
            for it in range(40):
                b=gen.randrange(20*a+1,a*a)
                u=r*((10*a+r-1)//r)
                k=b//u
                n=[u]*(k-1)+[b-(k-1)*u]
                assert sum(n)==b and min(n)>=10*a and max(n)<=21*a
                m=gen.randrange(a-r,round(a**1.5)+1)
                s=gen.choice((a-r,1,gen.randint(1,a-r)))
                tail=sorted([m//s+int(i<m%s) for i in range(s)],reverse=True)
                if it%3==0:
                    tail=[m+1-s]+[1]*(s-1)
                top=a*b-m
                g=[0]*(r-1)
                if it%2:
                    for _ in range(r):
                        j=gen.randrange(1,r)
                        h=gen.randrange(top//(4*r*j)+1)
                        g[j-1]+=h
                left=top-sum((i+1)*x for i,x in enumerate(g))
                g[0]+=left%r
                last=left//r
                x=[last+sum(g[j:]) for j in range(r)]
                assert sum(x+tail)==a*b and x[-1]>=a*b//(2*r)
                rem=g.copy()
                pieces=[]
                for i,w in enumerate(n):
                    y=[r*((w*t)//(b*r)) for t in g] if i<k-1 else rem.copy()
                    rem=[v-t for v,t in zip(rem,y)]
                    z=tail if i==k-1 else [0]*s
                    p=w*a-sum(z)-sum((j+1)*v for j,v in enumerate(y))
                    assert p%r==0 and p//r>=w*a//(4*r) and p//r>=z[0]
                    block=[p//r+sum(y[j:]) for j in range(r)]+z
                    assert sum(block)==w*a and block==sorted(block,reverse=True)
                    pieces.append(block)
                assert [sum(c) for c in zip(*pieces)]==x+tail
                assert n[-1]-r>=a
                labels+=1
                total+=k
                full+=int(s==a-r)
                ties+=int(0 in g)
    print('Last-block allocations:',labels,'with',total,'pieces,',ties,'top ties,',full,'full height')


if __name__=='__main__':
    allocation()
    finite()

