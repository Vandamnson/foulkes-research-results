"""Read the marked image filtration by eliminating exact derivative relations."""
from collections import Counter,defaultdict
from functools import cache
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"polarized-quotient"))
from singleton import multisets,lower
from mixed import coefficient
from minimum import binary


def raw(a,i,mu):
    for q in range(1,a+1):
        for y in multisets(q,i,mu):
            yield ((0,0),)*(a-q)+y


def operators(word):
    out=Counter()
    for j,v in enumerate(word):
        for axis,amt in enumerate(v):
            if amt:
                rem=word[:j]+word[j+1:]
                out[axis,tuple(sorted(rem+(lower(v,axis),)))]+=amt
                if axis==1:
                    out[2,tuple(sorted(rem+(lower(v,1,0),)))]+=amt
    return out


def info(word,i):
    parts=sorted(sum(x) for x in word if sum(x))
    if parts[-1]<i:
        return -1,-1,()
    # For several marked sites of degree i every corresponding row still
    # comes from this single word, with the same residual degree list.
    parts.pop()
    return len(parts),sum(x>1 for x in parts),tuple(parts)


def free(relations,words,small,check_slice):
    def priority(j):
        q,l,parts=words[j]
        if check_slice:
            return (q>=0,q>small or l==q,j)
        return q,l,j
    order=sorted(range(len(words)),key=priority)
    idx={v:j for j,v in enumerate(order)}
    # Least columns lead. An arbitrary suffix of this order has image
    # dimension equal to its number of free columns. Each leading
    # coordinate is a linear combination of later coordinates.
    buckets=[[] for _ in words]
    for eq in relations:
        work={idx[j]:v for j,v in eq.items()}
        buckets[min(work)].append(work)
    result=[]
    for head,bucket in enumerate(buckets):
        if not bucket:
            result.append(words[order[head]])
            continue
        first=min(range(len(bucket)),key=lambda t:len(bucket[t]))
        row=bucket.pop(first)
        for work in bucket:
            a,b=work[head],row[head]
            h=gcd(a,b)
            a//=h
            b//=h
            if b!=1:
                work={j:b*x for j,x in work.items()}
            for j,v in row.items():
                new=work.get(j,0)-v*a
                if new:
                    work[j]=new
                else:
                    del work[j]
            if work:
                scale=gcd(*work.values())
                if scale>1:
                    work={j:x//scale for j,x in work.items()}
                buckets[min(work)].append(work)
        bucket.clear()
    return result


@cache
def system(a,m,w):
    mu=(m,w)
    i=a+1
    relations=defaultdict(dict)
    words=[]
    for j,word in enumerate(raw(a,i,mu)):
        words.append(info(word,i))
        for dest,amt in operators(word).items():
            relations[dest][j]=amt
    return words,list(relations.values())


def run(a,small,s):
    i=a+1
    stat=Counter()
    for m in range(i,i+3):
        for w in range(1,min(m,6)+1):
            if 2*m+w>a*a:
                continue
            mu=(m,w)
            words,relations=system(a,m,w)
            basis=free(relations,words,small,False)
            assert len(basis)==coefficient(a,i,mu)
            marked=[(q,l) for q,l,_ in basis if q>=0]
            cap=len(marked)
            assert cap==coefficient(a,i,mu)-coefficient(a,a,mu)
            # The bottom piece restricts injectively to zero linear brackets.
            slice_basis=free(relations,words,small,True)
            assert sum(q>small or 0<=q==l for q,l,_ in slice_basis)==cap
            stat["types"]+=1
            stat["cap"]+=cap
            profiles=set(words)
            bottom=sum(q<=small for q,l in marked)
            stat["bottom"]+=bottom
            assert bottom<=sum(binary(i,parts)[w] for j,l,parts in profiles if 0<=j<=small and j==l)
            for q in range(small+1,a):
                dense=sum(j==q and l>s for j,l in marked)
                sparse=sum(j==q and l<=s for j,l in marked)
                raw_bound=sum(binary(i,parts)[w] for j,l,parts in profiles if j==q and l<=s)
                assert raw_bound>=sparse
                stat["dense"]+=dense
                stat["few nonlinear"]+=sparse
    assert stat["cap"]==stat["bottom"]+stat["dense"]+stat["few nonlinear"]
    print("a bottom cutoff nonlinear cutoff",a,small,s,dict(sorted(stat.items())),flush=True)


if __name__=="__main__":
    for args in ((4,1,0),(5,2,1),(6,2,1),(6,3,2),(7,3,2)):
        run(*args)
