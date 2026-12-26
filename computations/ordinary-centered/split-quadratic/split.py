"""Check the alternating signs and the two zero-sum groups in the splitting formula."""
from itertools import permutations
from math import factorial
from random import Random
P=1000003
rng=Random(81027)


def strict(a,top):
    if not a: yield ()
    for t in range(min(a,top),0,-1):
        if a-t<=t*(t-1)//2:
            for v in strict(a-t,t-1): yield (t,)+v


def edges(h):
    return [(i,i+j) for i,v in enumerate(h) for j in range(v)]


def grouping(h):
    a=sum(h)
    k=(a-1)//2
    E=set(edges(h))
    assert len(E)==a
    A={(0,0),(0,1),(1,1)}
    if len(h)>=4: B={(2,2),(2,3),(3,3)}
    elif len(h)==3: B={(2,2),(0,2),(1,2),(0,3),(1,3)}
    else: B={(i,j) for i in (0,1) for j in (2,3,4)}
    assert not A.intersection(B)
    for group in (A,B):
        assert group<=E and len(set(sum(group,())))<len(group)<=k


def determinant(rows):
    z=1
    rows=[list(v) for v in rows]
    for i,row in enumerate(rows):
        j=next((j for j in range(i,len(rows)) if rows[j][i]%P),None)
        if j is None:return 0
        if i!=j:
            z=-z
            rows[i],rows[j]=rows[j],rows[i]
        row=rows[i]
        z=z*row[i]%P
        f=pow(row[i],-1,P)
        for j in range(i+1,len(rows)):
            m=rows[j][i]*f%P
            if m:
                rows[j][i:]=[(x-m*y)%P for x,y in zip(rows[j][i:],row[i:])]
    return z


def group(k,r):
    v=[tuple(rng.randrange(P) for _ in range(r)) for _ in range(k)]
    v.append(tuple(-sum(x) for x in zip(*v)))
    assert all(sum(t)==0 for t in zip(*v))
    return v


def evaluate(h,full=False):
    k=(sum(h)-1)//2
    E=edges(h)
    Z=group(k,h[0])+group(k,h[0])
    sites=range(len(Z))
    def entry(s,t):
        x,y=Z[s],Z[t]
        return tuple((x[i]*y[j]+x[j]*y[i])%P for i,j in E)
    squares=[entry(i,i) for i in sites]
    v=sum((-1)**(s+t-k-1)*determinant([entry(s,t)]+[squares[i] for i in sites if i not in (s,t)])
          for s in range(k+1) for t in range(k+1,len(Z)))%P
    if full:
        def side(i):return int(i>k)
        alt=0
        for p in permutations(sites):
            if any(side(i)==side(j) for i,j in zip(p[::2],p[1::2])):continue
            sg=(-1)**sum(i>j for l,i in enumerate(p) for j in p[l+1:])
            alt+=sg*(side(p[1])-side(p[0]))*determinant([entry(*p[:2])]+[squares[i] for i in p[2:]])
        assert (alt-(-1)**k*2**(k+1)*factorial(k)**2*v)%P==0
    return v


if __name__=='__main__':
    for h in [(3,2),(4,2,1)]:
        print('full alternating sum',h,'reduced value',evaluate(h,True))
    for a in (11,13,15,17,19):
        count=0
        for h in strict(a,a-6):
            grouping(h)
            assert evaluate(h),h
            count+=1
        print('a',a,'shifted diagrams and nonzero evaluations',count)
