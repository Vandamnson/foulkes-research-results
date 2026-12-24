"""Two groups of columns with an exact minimum number of crossing edges."""
from collections import Counter
from functools import cache
from random import Random
from filling import fill,parts,transpose,mult
assert __debug__


def residual(b,q):
    # Retain an even and balanced list, sending q stubs across the cut.
    n=sum(b)-q
    assert n>=0 and n%2==0
    keep=[]
    k=n
    for x in b:
        keep.append(min(x,n//2,k))
        k-=keep[-1]
    assert k==0
    return tuple(keep),[i for i,(x,y) in enumerate(zip(b,keep)) for _ in range(x-y)]


def refined(b,l):
    a,c=b[:l],b[l:]
    U,W=sum(a),sum(c)
    H,T=max(a,default=0),max(c,default=0)
    q=max(U%2,2*H-U,2*T-W)
    assert q<=min(U,W) and U%2==q%2==W%2
    left,x=residual(a,q)
    right,y=residual(c,q)
    code=Counter()
    seq=[i for i,m in enumerate(left) for _ in range(m)]
    n=len(seq)//2
    code.update(zip(seq[:n],seq[n:]))
    code.update((i,l+j) for i,j in zip(x,y))
    code.update({tuple(i+l for i in A):m for A,m in fill(right).items()})
    assert b==tuple(sum(m for A,m in code.items() if i in A) for i in range(len(b)))
    assert all(len(A)==len(set(A)) and len(A)%2==0 for A in code)
    count=sum(code.values())
    assert count<=(U+q)//2+2*T<=max(H,U/2)+3*T+1
    assert len(code)<=2*len(b)**2+1
    return code,q


@cache
def minimum(b,l):
    if not any(b):
        return 0
    i=next(k for k,x in enumerate(b) if x)
    return min((int(i<l<=j)+minimum(tuple(x-int(k in (i,j)) for k,x in enumerate(b)),l)
                for j in range(i+1,len(b)) if b[j]),default=10000)


def main():
    seen=Counter()
    for n in range(2,24,2):
        for b in parts(n):
            if b[0]>n//2:
                continue
            for l in range(1,len(b)+1):
                code,q=refined(b,l)
                seen["all cuts"]+=1
                seen["odd cuts"]+=q%2
                seen["at least two crossings"]+=q>=2
                seen["tail imposes crossings"]+=q>max(sum(b[:l])%2,2*b[0]-sum(b[:l]))
                if n<=14:
                    assert minimum(b,l)==q
                    seen["exhaustive minimum comparisons"]+=1
                    groups=tuple(sorted((len(A),m) for A,m in code.items()))
                    assert mult(transpose(b),groups)>0
                    seen["Schur comparisons"]+=1
    rand=Random(5557)
    for w in (4,9,16,25,31,50):
        for _ in range(80):
            b=[0]*w
            for j in range(w*8):
                for k in rand.sample(range(w),2):
                    b[k]+=1
            b=tuple(b)
            code,q=refined(b,rand.randrange(1,w))
            seen["unsorted lists"]+=1
    assert seen["tail imposes crossings"]
    for key,value in sorted(seen.items()):
        print(key,value)


if __name__=="__main__":
    main()
