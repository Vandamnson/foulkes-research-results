"""Exact compressed diagrams. Use powers of two only for these size checks."""
from collections import Counter
from math import isqrt
assert __debug__


def trans(p):
    d=0
    q=[]
    for i,(v,k) in enumerate(p):
        d+=k
        q.append((d,v-(p[i+1][0] if i+1<len(p) else 0)))
    return q[::-1]


def bounds():
    cnt=Counter()
    for M in range(80,3001,9):
        a=1<<M
        s=isqrt(2*a-1)+1
        J=(6*M+99)//100
        v=[(a>>(j+1),(2**j+(j+1)**2-1)//(j+1)**2) for j in range(J+1)]
        n=sum(k for _,k in v)
        assert n<s<v[-1][0]
        tail=trans(v)
        assert tail[0][1]>s
        p=v+[(s,s-n),(n,tail[0][1]-s)]+tail[1:]
        assert p==trans(p)
        assert len(p)==2*J+3
        assert all(h>0 for _,h in p)
        size=sum(u*k for u,k in p)
        assert size==s*s+2*sum((u-s)*k for u,k in v)
        assert size<7*a
        assert sum(k for _,k in p)==a//2
        assert all(u<=3*w for (u,x),(w,y) in zip(v,v[1:]))
        assert v[-1][0]**20<a**19
        cnt["compressed symmetric diagrams"]+=1
        # Deliberately larger surrogate exponent 1/500 than in the theorem.
        for j in (M//40,M//30,M//20):
            u,k=v[j]
            if k>2**(M//500):
                assert u**10>a**9
                cnt["large repeated rows"]+=1
        if M>=1000:
            assert max(k for u,k in v)>2**(M//500)
    for k,v in cnt.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    bounds()
