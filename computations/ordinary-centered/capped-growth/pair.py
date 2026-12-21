"""Exact ranks for the last pair in one scalar variable, plus transfer tests."""
from collections import Counter
from itertools import combinations_with_replacement, product
from cohomology import rank
from caps import partitions


def quotient(n,b,d):
    ans = []
    for low in partitions(d-1,n,b):
        if len(low)!=n:
            continue
        row = Counter()
        for i,w in enumerate(low):
            if w<b:
                row[tuple(sorted(low[:i]+(w+1,)+low[i+1:],reverse=True))]+=1
        ans.append(row)
    return ans


def pair():
    tests = lost = useful = strict = controls = 0
    example = None
    for n in [3,4,5,6]:
        for b in range(4,13):
            for B in range(4,min(2*b,12)+1,2):
                for d in range(B+n-2,B+(n-2)*(B//2-1)+1):
                    profiles = [p for p in partitions(d-B,n-2,B//2-1) if len(p)==n-2]
                    if not profiles:
                        continue
                    rel = quotient(n,b,d)
                    columns = [{(B//2,B//2)+p:1} for p in profiles]
                    image = rank(rel+columns)-rank(rel)
                    if b<B:
                        controls += image<len(columns)
                        if image<len(columns) and image>0 and example is None:
                            example = (n,b,B,d,len(columns),image)
                        continue
                    # The factor (sum x)^(b+1-B) in the recovered relation.
                    degree = d-b-1
                    error = sum(len(p)==n-2 for p in partitions(degree,n-2,b)) if degree>0 else 0
                    lower = max(0,len(columns)-error)
                    assert lower<=image<=len(columns)
                    tests += 1
                    lost += image<len(columns)
                    useful += lower>0
                    strict += lower<image
    assert tests and useful and controls and strict
    print("Pair cases, nonzero lower bounds, lost ranks, strict bounds",tests,useful,lost,strict)
    print("Controls with rank losses at b below B",controls)
    print("Control n b B d input image",example)


def powers(h,k):
    return [tuple(t.count(i) for i in range(h))
            for t in combinations_with_replacement(range(h),k)]


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def detectors():
    count = 0
    control = 0
    for h in range(2,5):
        for d in [h-1,h,h+1]:
            degrees = [1,2]+[1]*(d-2) if d>=2 else [1]
            rows = []
            for ordered in product(powers(h,1),*(powers(h,k) for k in degrees)):
                x,*other = ordered
                out = {}
                for j,y in enumerate(other):
                    out[j,tuple(other[:j]+[add(x,y)]+other[j+1:])] = 1
                rows.append(out)
            r = rank(rows)
            assert (r==len(rows))==(d>=h)
            count += len(rows)
            control += len(rows)-r
    print("Linear detector columns and losses below the spanning threshold",count,control)
    n = 0
    for h in range(2,6):
        rows = []
        for x,y in product(powers(h,2),repeat=2):
            r = Counter()
            r[0,tuple(sorted((x,y)))] = 1
            for i,c in enumerate(x):
                if c:
                    z = tuple(int(i==j) for j in range(h))
                    r[1,tuple(u-v for u,v in zip(x,z)),add(y,z)] += c
            rows.append(r)
        assert rank(rows)==len(rows)
        n += len(rows)
    print("Double-site joint detector columns",n)


if __name__=="__main__":
    pair()
    detectors()
