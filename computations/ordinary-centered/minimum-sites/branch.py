"""Exact first-row branching checks, using only integer monomial counts."""
from functools import cache
from itertools import permutations
from collections import Counter

@cache
def monomials(total, rank):
    if rank == 0:
        return ((),) if total == 0 else ()
    return tuple((i,)+b for i in range(total+1) for b in monomials(total-i,rank-1))

def partitions(total, rank, cap=None):
    if rank == 0:
        if total==0:
            yield ()
        return
    if cap is None:
        cap = total
    for i in range(min(total,cap), -1, -1):
        if total > i*rank:
            break
        for b in partitions(total-i,rank-1,i):
            yield (i,)+b

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

@cache
def pleth(n,c,r):
    if n == 0:
        return {(0,)*r: 1}
    d = Counter()
    for s in range(1,n+1):
        for w in monomials(c,r):
            ws = tuple(x*s for x in w)
            for u,m in pleth(n-s,c,r).items():
                d[add(ws,u)] += m
    assert all(m%n==0 for m in d.values())
    return {u:m//n for u,m in d.items()}

@cache
def shifts(r):
    return tuple((tuple(w-i for i,w in enumerate(p)), (-1)**sum(i>j for l,i in enumerate(p) for j in p[l+1:]))
                 for p in permutations(range(r)))

def coefficient(ch,lam):
    return sum(e*ch.get(add(lam,w),0) for w,e in shifts(len(lam)))

def product(A,B):
    d=Counter()
    for a,m in A.items():
        for b,t in B.items():
            d[add(a,b)] += m*t
    return d

def check(n,c,r):
    P=pleth(n,c,r)
    marks=[]
    bounds=[]
    for p in range(n+1):
        A=pleth(p,c-1,r)
        B=pleth(n-p,c,r-1)
        B={(p,)+b:m for b,m in B.items()}
        marks.append(product(A,B))
        bounds.append(product(A,pleth(n-p,c,r)))
    assert sum(marks,Counter())==Counter(P)
    counts=Counter()
    for lam in partitions(n*c,r):
        counts['tested']+=1
        gap=lam[0]-lam[1]
        original=coefficient(P,lam)
        terms=[coefficient(X,lam) for X in marks]
        assert sum(terms)==original
        low=sum(terms[:gap+1])
        opposite=0 if gap>=n else coefficient(bounds[gap],(lam[1],)+lam[1:])
        assert all(v>=0 for v in terms[:gap+1]), (lam,n,c,terms)
        assert original>=low and original-low<=opposite, (lam,n,c,terms,original,low,opposite)
        counts['nonzero']+=bool(original)
        counts['positive_error']+=original>low
        counts['positive_both']+=original>low>0
        counts['cancellation']+=any(v<0 for v in terms[gap+1:])
        counts['strict_upper']+=original-low<opposite
        if original>low>0 and any(v<0 for v in terms[gap+1:]) and opposite>original-low and not counts['example']:
            counts['example']=1
            print('example:',n,c,lam,'coefficient',original,'summands',terms,'upper error',opposite)
    del counts['example']
    print((n,c,r),dict(counts),flush=True)
    return counts

def main():
    totals=Counter()
    for n,c,r in [(2,4,2),(3,4,3),(4,3,4),(4,4,4),(4,5,4),(5,3,5),(5,4,5),(5,5,4),(5,6,4),(6,5,4),(6,6,4),(7,6,3),(7,7,3),(8,7,3)]:
        totals+=check(n,c,r)
        pleth.cache_clear()
    print('total',dict(totals))

if __name__=='__main__':
    main()
