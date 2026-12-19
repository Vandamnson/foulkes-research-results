"""Highest moments for a vector fixed to its first basis vector."""
from collections import Counter
from itertools import product
from rotation import apply, kernel, vectors
from compare import test, partitions, direct
assert __debug__


def basis(sigma,theta):
    p = len(sigma)+1
    modes = sorted(y+x for x in product(*(range(i+1) for i in theta)) if sum(x)
                   for y in vectors(1+sum(x),p))
    def visit(start,remain):
        if not any(remain):
            yield ()
            return
        for j in range(start,len(modes)):
            item = modes[j]
            if all(i>=v for i,v in zip(remain,item[1:])):
                sub = tuple(i-v for i,v in zip(remain,item[1:]))
                for seq in visit(j,sub):
                    yield (item,)+seq
    return [{seq:1} for seq in visit(0,sigma+theta)]


def contract(f,p,i,j):
    result = Counter()
    for mon,c in f.items():
        for a,mult in Counter(mon).items():
            if not (a[i] and a[j]):
                continue
            b = list(a)
            b[i] -= 1
            b[j] -= 1
            tail = list(mon)
            tail.remove(a)
            if any(b[p:]):
                tail.append(tuple(b))
            elif not b[0]:
                continue
            result[tuple(sorted(tail))] += c*mult*a[i]*a[j]
    return {m:v for m,v in result.items() if v}


def source(a,sigma,theta):
    p = len(sigma)+1
    cols = basis(sigma,theta)
    for i in range(p):
        for j in range(p,p+len(theta)):
            cols = kernel(cols,lambda f:contract(f,p,i,j))
    for j in list(range(2,p))+list(range(p+1,p+len(theta))):
        cols = kernel(cols,lambda f:apply(f,p,j-1,j,'highest'))
    limit = len(cols)
    def obstruction(f):
        out = {}
        for k in {len(m) for m in f}:
            block = {m:c for m,c in f.items() if len(m)==k}
            if k<=a:
                if p==1:
                    continue
                for _ in range(a-k+1):
                    block = apply(block,p,0,1,"highest")
                    if not block:
                        break
            out.update(block)
        return out
    return limit,len(kernel(cols,obstruction))


def odd():
    total = 0
    for n,d in ((2,3),(3,3),(4,3),(3,5),(4,5),(5,3)):
        count = 0
        for lam in partitions(n*d,n):
            padded = lam+(0,)*(n-len(lam))
            c = d+1
            gamma = tuple(c-i for i in reversed(padded) if i<c)
            theta = tuple(i-c for i in padded if i>c)
            if sum(theta)>3:
                continue
            _,s = source(n,gamma[1:],theta)
            assert s == direct(n,d,lam),(n,d,lam,gamma,theta,s)
            count += 1
        total += count
        print("outer",n,"inner",d,"direct comparisons",count)
    print("odd direct total",total)


def run():
    total = drops = stable = 0
    for b in (5,7,9):
        for h in range(5):
            for sigma in partitions(h,2):
                for e in range(3):
                    v = h+2-e
                    if v>4 or (v==4 and len(sigma)>1):
                        continue
                    for theta in partitions(v,2):
                        if len(sigma)+len(theta)>b-2 or (v==4 and len(theta)>1):
                            continue
                        data = test(b,sigma,theta,b<=5)
                        if data is None:
                            continue
                        S,T,A,B = data
                        assert source(b-1,sigma,theta) == (A,S),(b,sigma,theta,S,A)
                        if b-1>=v+max(sigma,default=0):
                            assert S==A
                            stable += 1
                        total += 1
                        drops += A>S
    print(total,"source checks,",drops,"positive losses,",stable,"in the stated stable range")
    for b in (5,7,9,11):
        A,S = source(b-1,(3,),(5,))
        directS,_,directA,_ = test(b,(3,),(5,),b==5)
        assert (A,S)==(directA,directS)
        print("sigma=(3) theta=(5) b",b,"limit",A,"source",S)


if __name__=="__main__":
    odd()
    run()
