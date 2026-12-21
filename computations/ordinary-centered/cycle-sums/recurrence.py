"""Direct group-algebra identities for the distinguished-letter recurrence."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from math import factorial
from fractions import Fraction as Q


def add(out,src,mult=1):
    for p,v in src.items():
        out[p]+=mult*v


def mul(p,q):
    return tuple(p[j] for j in q)


def trans(n,i,j):
    return tuple(i if s==j else j if s==i else s for s in range(n))


def pattern(k):
    # One representative per distinguished cycle size and remaining cycle type.
    seen=set()
    for p in permutations(range(k+1)):
        if p[k]!=0 or any(i==j for i,j in enumerate(p)):
            continue
        c=[]
        taken=set()
        for i in range(k+1):
            if i in taken:
                continue
            b=len(taken)
            while i not in taken:
                taken.add(i)
                i=p[i]
            c.append(len(taken)-b)
        key=c[0],tuple(sorted(c[1:]))
        if key not in seen:
            seen.add(key)
            yield p


def weights(h,which):
    # Normalization b_rho * h!/class_size(rho) is already in each weight.
    for p in permutations(range(h)):
        if any(x==i for i,x in enumerate(p)):
            continue
        pairs=sum(p[p[i]]==i for i in range(h))//2
        yield p, (1 if which==0 else (-1)**h*(1+pairs))


def embed(n,p,seq):
    u=list(range(n))
    for i,v in enumerate(p):
        u[seq[i]]=seq[v]
    return tuple(u)


def check(m,which):
    A=tuple(range(1,m+1))
    @cache
    def F(B):
        if len(B)<=1:
            return Counter({tuple(range(m+1)):1})
        out=F(B[1:]).copy()
        for l in range(2,len(B)+1):
            for c in combinations(B[1:],l-1):
                for p,f in weights(l,which):
                    r=embed(m+1,p,B[:1]+c)
                    for s,g in F(tuple(x for x in B[1:] if x not in c)).items():
                        out[mul(r,s)]+=f*g
        return out

    @cache
    def M(p):
        out=Counter()
        for c in permutations(A,len(p)-1):
            z=embed(m+1,p,(0,)+c)
            for s,f in F(tuple(i for i in A if i not in c)).items():
                out[mul(z,s)]+=f
        return out

    free=hits=attachments=multi=0
    for k in range(1,m+1):
        for p in pattern(k):
            free+=1
            q=tuple(0 if j==k else j for j in p[:-1])
            left=Counter()
            for j in A:
                swap=trans(m+1,0,j)
                for r,f in M(q).items():
                    left[mul(swap,r)]+=f
            right=M(p).copy()
            for j in range(1,k):
                add(right,M(mul(trans(k,0,j),q)))
                hits+=1
            for l in range(2,m-k+2):
                for s,f in weights(l,which):
                    rel=q+tuple(k+i for i in s)
                    # (l-1)! orderings of the extra labels in the block.
                    add(right,M(mul(trans(k+l,0,k),rel)),Q(f,factorial(l-1)))
                    attachments+=1
                    multi+=int(l>=4 and s[s[0]]==0)
            for t in left.keys()|right.keys():
                assert left[t]==right[t],(p,q,t,left[t],right[t])
    return free,hits,attachments,multi


if __name__=="__main__":
    total=[0]*4
    for m in range(1,7):
        for mode in (0,1):
            total=[x+y for x,y in zip(total,check(m,mode))]
    assert min(total)>0
    print("Recurrences, repeated letters, attachments, with disjoint secondary cycles",*total)
