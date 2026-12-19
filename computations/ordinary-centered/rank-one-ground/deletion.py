"""Delete all moments on the first h positive letters through X degree t.
Compare the entire restricted highest kernel with the image of the full one.
"""
from itertools import product
from collections import Counter
from functools import cache
from pathlib import Path
import sys
from residual import kernel
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"mixed-center"))
from mixed import mixed
assert __debug__


def compare(D,n,gamma,theta,h,t):
    p = len(gamma)
    cap = gamma+theta
    assert sum(gamma)-sum(theta)==D*n
    gen = [v for v in product(*(range(i+1) for i in cap))
           if sum(v[:p])-sum(v[p:])==D]
    def deleted(v):
        return not any(v[h:p]) and sum(v[p:])<=t
    def visit(i,wt,k):
        if not k:
            if any(wt): return
            yield ()
            return
        for j in range(i,len(gen)):
            m = gen[j]
            if all(a>=b for a,b in zip(wt,m)):
                r = tuple(a-b for a,b in zip(wt,m))
                for tail in visit(j,r,k-1):
                    yield (m,)+tail
    raw = list(visit(0,cap,n))
    @cache
    def survives(mon):
        return not any(deleted(m) for m in mon)
    def restrict(f):
        return {m:v for m,v in f.items() if survives(m)}
    def step(f,i,j,contract,cut):
        out = Counter()
        for mon,v in f.items():
            for m,q in Counter(mon).items():
                if not m[j] or contract and not m[i]:
                    continue
                u = list(m)
                u[j] -= 1
                u[i] += -1 if contract else 1
                if cut and deleted(u):
                    continue
                tail = list(mon)
                tail.remove(m)
                out[tuple(sorted(tail+[tuple(u)]))] += v*q*m[j]*(m[i] if contract else 1)
        return {m:v for m,v in out.items() if v}
    def high(cut):
        cols = [{m:1} for m in raw if not cut or survives(m)]
        for j in range(p,len(cap)):
            for i in range(p):
                cols = kernel(cols,lambda f:step(f,i,j,True,cut))
        for j in (*range(1,p),*range(p+1,len(cap))):
            cols = kernel(cols,lambda f:step(f,j-1,j,False,cut))
        return cols
    full,small = high(False),high(True)
    lost = len(kernel(full,restrict))
    return len(full),len(full)-lost,len(small)


def run():
    from math import comb
    trials = positive = 0
    def evaluate(D,n,gamma,theta,h,t,verbose=False):
        nonlocal trials,positive
        m = sum(comb(D+i+h-1,h)*(comb(i+len(theta)-1,i) if theta else int(i==0))
                for i in range(t+1))
        assert gamma.count(gamma[0])>=h+m
        dims = compare(D,n,gamma,theta,h,t)
        assert len(set(dims))==1 and dims[0]==mixed(n,D,1,gamma,theta)
        if verbose:
            print(D,n,gamma,theta,h,t,"M",m,"full, image, restricted",dims,flush=True)
        trials += 1
        positive += dims[0]>0
    for p in (2,3,4):
        for h in range(1,p):
            for g in (2,3,4):
                for t in range(4):
                    n = p*g-t
                    if n<p+int(t>0) or n>8 or (p*g>10 and t>=2):
                        continue
                    evaluate(1,n,(g,)*p,(t,) if t else (),h,0)
    for case in [(1,5,(2,)*4,(3,),1,1),(1,5,(2,)*4,(3,),3,0),
                 (2,4,(4,)*3,(4,),1,0),(2,5,(2,)*5,(),2,0),
                 (3,4,(3,)*4,(),1,0)]:
        evaluate(*case,True)
    print(trials,"deletion checks,",positive,"nonzero")
    for case,expected in [((2,3,(3,3),(),1,0),(0,0,1)),((1,3,(2,2),(1,),1,1),(1,0,0))]:
        dims = compare(*case)
        assert dims==expected
        print("Outside the hypothesis",case,dims)


if __name__=="__main__":
    run()
