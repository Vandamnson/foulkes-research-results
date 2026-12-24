"""Multigraph filling, transposition and tensor constituents."""
from collections import Counter
from functools import cache
from random import Random
from sectors import parts,character,chi
assert __debug__


def transpose(shape):
    return tuple(sum(t>=j for t in shape) for j in range(1,max(shape,default=0)+1))


def fill(b):
    assert sum(b)%2==0 and 2*max(b,default=0)<=sum(b)
    H=max(b,default=0)
    vertices=[i for i,n in enumerate(b) for _ in range(n)]
    h=sum(b)//2
    pairs=Counter(zip(vertices[:h],vertices[h:]))
    match=[set() for _ in range(2*H)]
    intervals=1
    for (x,y),m in sorted(pairs.items()):
        assert x!=y
        for block in match:
            if x not in block and y not in block:
                block.update((x,y))
                m-=1
                if not m:
                    break
        assert m==0
        n=1+sum(p!=q for p,q in zip(match,match[1:]))
        assert n<=intervals+1
        intervals=n
    code=Counter(tuple(sorted(q)) for q in match if q)
    assert all(len(q)%2==0 for q in code)
    assert len(code)<=len(b)**2+1 and sum(code.values())<=2*H
    assert b==tuple(sum(m for q,m in code.items() if i in q) for i in range(len(b)))
    return code


@cache
def mult(shape,groups):
    result=sum(x*chi(shape,p) for p,x in character(groups).items())
    assert result>=0 and result.denominator==1
    return int(result)


def check():
    seen=Counter()
    for n in range(2,24,2):
        for b in parts(n):
            if b[0]>n//2:
                continue
            code=fill(b)
            seen["exact packings"]+=1
            if n>16:
                continue
            groups=tuple(sorted((len(q),m) for q,m in code.items()))
            mu=transpose(b)
            # Multiplicity in the actual symmetric products after transposition.
            v=mult(mu,groups)
            assert v>0
            seen["positive Schur tests"]+=1
            seen["multiplicities above one"]+=v>1
    rng=Random(820)
    for w in (5,10,20,40,80):
        for _ in range(60):
            b=[0]*w
            for j in range(8*w):
                for i in rng.sample(range(w),2):
                    b[i]+=1
            rng.shuffle(b)
            fill(tuple(b))
            seen["unordered residual tests"]+=1
    for key,n in sorted(seen.items()):
        print(key,n)
    print("no loopless realization when maximum is too large", (7,2,1))
    assert mult((1,)*6,((2,3),))==0


if __name__=="__main__":
    check()
