"""Direct ordinary derivatives and independent monomial-plethysm enumeration."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import gcd

cache=lru_cache(None)
def tuples(d,n):
    if not n:
        if not d: yield ()
        return
    if n==1:
        yield (d,)
        return
    for i in range(d+1):
        for t in tuples(d-i,n-1):
            yield (i,)+t

@cache
def plethysm(n,d,r):
    A=[Counter() for _ in range(n+1)]
    A[0][(0,)*r]=1
    for m in tuples(d,r):
        for k in range(n):
            for t,c in A[k].items():
                A[k+1][tuple(x+y for x,y in zip(t,m))]+=c
    return A[-1]

def coeff(n,d,mu):
    assert sum(mu)==n*d
    r=len(mu)
    A=plethysm(n,d,r)
    value=0
    for p in permutations(range(r)):
        sign=(-1)**sum(p[i]>p[j] for i,j in combinations(range(r),2))
        value+=sign*A[tuple(mu[i]+p[i]-i for i in range(r))]
    assert value>=0
    return value

def kernel(b,s,q,theta,marker):
    r=len(theta)
    alt=q%2
    mons=[m for d in range(s,q+int(marker)) for m in tuples(d,r)]
    ix={m:i for i,m in enumerate(mons)}
    cols=[]
    def solve(i,k,wt,pr):
        if not k:
            if not sum(wt) and (not marker or sum(mons[pr[0]])==s):
                cols.append(pr)
                if len(cols)>500: raise OverflowError
            return
        if i>=len(mons) or k*sum(mons[i])>sum(wt) or sum(wt)>(q-1+int(marker))*k:
            return
        for j in range(i,len(mons)):
            m=mons[j]
            if sum(m)*k>sum(wt): break
            if any(x>y for x,y in zip(m,wt)): continue
            solve(j+alt,k-1,tuple(y-x for x,y in zip(m,wt)),pr+(j,))
    solve(0,b,theta,())
    # combined row raising and simultaneous derivatives, using integer elimination.
    rank={}
    maxbits=0
    for col in cols:
        v=Counter()
        for j,u in enumerate(col):
            m=mons[u]
            for l,c in enumerate(m):
                if c==0: continue
                for op in (1,-1):
                    if op==1 and l==0: continue
                    if op==-1 and sum(m)==s:continue
                    new=list(m)
                    new[l]-=1
                    if op==1: new[l-1]+=1
                    w=ix[tuple(new)]
                    rest=col[:j]+col[j+1:]
                    if alt and w in rest: continue
                    sign=(-1)**(alt*(j+sum(y<w for y in rest)))
                    v[(op,l,tuple(sorted(rest+(w,))))]+=sign*c
        v={k:c for k,c in v.items() if c}
        while v:
            key=min(v)
            if key not in rank:
                rank[key]=v
                break
            a=rank[key]
            alpha,beta=a[key],v[key]
            v={k:alpha*v.get(k,0)-beta*a.get(k,0) for k in v.keys()|a.keys()}
            h=gcd(*v.values())
            maxbits=max(maxbits,max(abs(c).bit_length() for c in v.values()))
            v={k:c//h for k,c in v.items() if c}
    return len(cols)-len(rank),len(cols),maxbits

def parts(n,k,limit):
    if not k:
        if not n:yield ()
        return
    for x in range(min(limit,n),-1,-1):
        if x*k<n: break
        for t in parts(n-x,k-1,x):
            yield (x,)+t

def test():
    stats = Counter()
    examples = {}
    for a in range(2,10):
        for b in range(a+1,min(a+5,12)):
            for length in range(2,min(a,4 if a<=6 and b<=8 else 3)+1):
                for label in parts(a*b,length,a*b):
                    q = label[1]
                    if q<b or not label[-1]:
                        continue
                    gap = b-a
                    N = label[0]-q
                    S = coeff(a,b,label)
                    T = coeff(b,a,label)
                    previous = (label[0]-a,)+label[1:]
                    sm = coeff(a,b-1,previous) if N>=a else 0
                    tm = coeff(b-1,a,previous) if N>=a else 0
                    ds,dt = S-sm,T-tm
                    assert 0<=ds<=dt,(a,b,label,ds,dt)
                    stats["labels"] += 1
                    stats["first order"] += N<a
                    stats["tied"] += N==0
                    stats["positive source increment"] += ds>0
                    stats["strict"] += ds<dt
                    stats["target increment below full source"] += dt<S
                    if dt<S and (gap,q%2) not in examples:
                        examples[gap,q%2] = (a,b,label,S,T,sm,tm)
                    # Test both complemented kernels on the smaller ranks.
                    if a>6 or b>7 or q>10:
                        continue
                    s = q-a
                    sigma = tuple(x for x in (q,)*(a-length)
                                  +tuple(q-y for y in label[:1:-1]) if x)
                    theta = (q,)*gap+sigma
                    assert sum(sigma)==(s-gap)*a+N and sum(theta)==s*b+N
                    if len(theta)>3:
                        continue
                    for marker,sites,floor,shape,expected in [
                        (True,a,s-gap,sigma,ds),(False,b,s,theta,dt)]:
                        branch = "minimum" if marker else "capped"
                        try:
                            actual,columns,bits = kernel(sites,floor,q,shape,marker)
                        except OverflowError:
                            stats[branch+" skipped above 500 columns"] += 1
                            continue
                        assert actual==expected,(a,b,label,branch,actual,expected)
                        stats[branch+" odd" if q%2 else branch+" even"] += 1
                        stats[branch+" positive"] += actual>0
                        stats[branch+" max columns"] = max(stats[branch+" max columns"],columns)
                        stats[branch+" max bits"] = max(stats[branch+" max bits"],bits)
            plethysm.cache_clear()
    for k,v in sorted(stats.items()):
        print(k,v)
    print("Examples with T-Tminus < S")
    for k,v in sorted(examples.items()):
        print("gap, q parity",k, "a,b,label,S,T,Sminus,Tminus",v)


if __name__=='__main__':
    test()
