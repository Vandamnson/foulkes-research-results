"""Weight-by-weight rank increase for the kernel of Sym^(m-1) tensor V -> Sym^m."""
from collections import Counter
from fractions import Fraction as Q
from math import ceil, exp, log, perm
from branching import dim, laws


def trace(K,omit=(),B=73,L=3):
    # K fills the weight space of Sym^(m-1) tensor V. The multiplication
    # kernel is the sum-zero subspace on the letters of positive content.
    # For each retained equal-content set, split off its standard summand.
    totals=Counter(x for i,x in enumerate(K) if i not in omit)
    log_base=0
    dimension=sum(x>0 for x in K)-1
    multiples=[]
    for x,j in totals.items():
        l=min(L,j)
        b=B+2*x
        log_base+=sum(log(1+i/b) for i in range(l))
        if x and j>1:
            # For l chosen labels the standard projector has trace l-1.
            # Averaging makes that projector scalar on the j-1 dimensional type.
            diff=(l-1)/(j-1)*log((b-1)/(b+l-1))
            multiples.append((j-1,diff))
    out=dimension-sum(k for k,_ in multiples)
    assert out>=0
    out+=sum(k*exp(v) for k,v in multiples)
    return out*exp(log_base)


def rank(matrix):
    a=[list(map(Q,row)) for row in matrix]
    t=0
    for j in range(len(a[0])):
        v=next((i for i in range(t,len(a)) if a[i][j]),None)
        if v is None:
            continue
        a[t],a[v]=a[v],a[t]
        for i in range(t+1,len(a)):
            if a[i][j]:
                s=a[i][j]/a[t][j]
                a[i]=[x-s*y for x,y in zip(a[i],a[t])]
        t+=1
    return t


def transfer(K,k):
    # i=0, new site last. One tensor index is distinguished.
    supp=[i for i,x in enumerate(K) if x>0]
    def column(i):
        v=[0]*(len(K)+1)
        v[i]=perm(K[0]-int(i==0),k)
        if i==0 and k:
            v[-1]=k*perm(K[0]-1,k-1)
        return v
    old=column(supp[0])
    a=[[x-y for x,y in zip(column(i),old)] for i in supp[1:]]
    assert all(sum(row)==0 for row in a)
    assert rank(a)==len(supp)-1
    result=(K[0]-k,)+K[1:]+(k,)
    assert all(not x or result[i] for r in a for i,x in enumerate(r))
    assert trace(result,(0,len(K)))+1e-10>=trace(K,(0,))
    return result


def check():
    steps = kchecks = injections = 0
    minratio = 1
    for m in range(3,14):
        for n in range(2,7):
            # For a hook there are |supp|-1 copies at K by the kernel model.
            def hook(j):
                if m<=7:
                    return laws((m-1,1)+(0,)*(j-2))
                def comp(total,r):
                    if r==1:
                        yield (total,)
                    else:
                        for i in range(total+1):
                            for w in comp(total-i,r-1):
                                yield (i,)+w
                return {K:sum(x>0 for x in K)-1 for K in comp(m,j) if max(K)<m}
            w,t=hook(n),hook(n+1)
            assert sum(w.values())==dim((m-1,1)+(0,)*(n-2))
            assert sum(t.values())==dim((m-1,1)+(0,)*(n-1))
            z=sum(trace(k) for k in w)
            assert abs(sum(trace(k)*k[0] for k in w)/z-m/n)<1e-9
            limit=ceil(m/(2*n))
            portion=0
            used=set()
            for K,c in w.items():
                assert c==sum(x>0 for x in K)-1
                assert trace(K,(0,))==trace(K+(0,),(0,n))
                kchecks+=1
                if K[0]<limit:
                    continue
                portion+=trace(K,(0,))
                for k in range(m//(2*n)+1):
                    out=transfer(K,k)
                    assert out not in used and t[out]>=c
                    used.add(out)
                    injections+=1
            p=portion/z
            assert p>0
            target=sum(trace(k,(0,n)) for k in t)
            assert target+1e-8>=(m//(2*n)+1)*portion
            minratio=min(minratio,p)
            steps+=1
    print("Rank comparisons, reduced weight equalities, disjoint injections",steps,kchecks,injections)
    print("Minimum reduced starting trace / full old trace %.6f"%minratio)


if __name__=="__main__":
    check()
