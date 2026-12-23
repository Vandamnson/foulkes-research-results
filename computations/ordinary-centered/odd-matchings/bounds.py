"""Direct graph costs for each size pattern, before and after evaluating one factor."""
from itertools import combinations
assert __debug__


def threshold(p):
    return max(6*p-5,4*p-1+(p-1)**2//4)


def parts(n,cap):
    if not n:
        yield ()
    for t in range(1,min(n,cap)+1):
        for tail in parts(n-t,t):
            yield (t,)+tail


def verify(p,a,r):
    m=len(r)
    h=m-1
    assert sum(r)==p and max(r)<=p-m+1
    donors=[a-t for t in r]
    assert min(donors)>=m and h<(a+1)//2
    if m<2:
        return 0
    assert min(donors)>3*(m-3)+m-1
    assert a+3*(m-2)+m-2<sum(sorted(donors)[:2])
    # Distinct sizes give representatives of all possible omitted vertices.
    cases=[None]+[r.index(t) for t in sorted(set(r))]
    count=0
    for j in cases:
        H=list(range(-h,0))
        Y=[i for i in range(m) if i!=j]
        n=min([a+1]+[donors[i]+1 for i in Y])
        cost={u:(0 if j is None else 1+r[j]) for u in H}
        cost.update({v:int(j is not None) for v in Y})
        edges={(u,v):1 for u,v in combinations(H,2)}
        edges.update({(u,v):r[v]+1 for u in H for v in Y})
        totals={i:0 for i in H+Y}
        for (u,v),k in edges.items():
            totals[u]+=k
            totals[v]+=k
        for (u,v),k in edges.items():
            row=k*(cost[u]+cost[v])+totals[u]+totals[v]-2*k
            assert row<n
            assert row+p-m+1<=threshold(p)
            count+=1
    return count


if __name__=='__main__':
    total=0
    for p in range(4,26):
        a=threshold(p)+(threshold(p)%2==0)
        size=0
        rows=0
        for r in parts(p,p):
            rows+=verify(p,a,r)
            size+=1
        total+=rows
        print('p',p,'first odd a',a,'profiles up to order',size,'edge rows',rows)
    print('edge rows',total)
