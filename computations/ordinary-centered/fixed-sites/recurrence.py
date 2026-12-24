"""Two-color version of the distinguished-letter recurrence, before division by Z_A."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from math import factorial, prod

assert __debug__


def multiply(p,q):
    return tuple(p[j] for j in q)


def swap(n,j):
    return tuple(j if i==0 else 0 if i==j else i for i in range(n))


def embed(n,p,labels):
    result=list(range(n))
    for i,j in enumerate(p):
        result[labels[i]]=labels[j]
    return tuple(result)


def cycles(p):
    seen=set()
    result=[]
    for i in range(len(p)):
        if i in seen:
            continue
        start=len(seen)
        while i not in seen:
            seen.add(i)
            i=p[i]
        result.append(len(seen)-start)
    return tuple(result)


def canon(sizes):
    result=[]
    for l in sizes:
        j=len(result)
        result.extend(range(j+1,j+l))
        result.append(j)
    return tuple(result)


def z(sizes):
    return prod(k**v*factorial(v) for k,v in Counter(sizes).items())


@cache
def blocks(p,q):
    # Each class has a signed coefficient and a separate per-permutation weight.
    out={}
    for a in permutations(range(p)):
        for b in permutations(range(q)):
            r=tuple(sorted(cycles(a)))
            s=tuple(sorted(cycles(b)))
            if not (r or s) or (1 in r+s and max(p,q)>1):
                continue
            w=(-1)**(p+len(r)+len(s))*(2+q+r.count(2)+3*s.count(3))
            out.setdefault((r,s,w),[]).append((a+tuple(p+i for i in b),w*z(r)*z(s)))
    return out


def add(a,b,m=1):
    for k,v in b.items():
        a[k]+=m*v


def test(m,h,tally):
    A=tuple(range(1,m+1))
    B=tuple(range(m+1,m+h+1))
    n=1+m+h

    @cache
    def central(s,t):
        if not s and not t:
            return {tuple(range(n)):1}
        out=Counter(central(s[1:],t) if s else central(s,t[1:]))
        for p in range(int(bool(s)),len(s)+1):
            for q in range(int(not s),len(t)+1):
                for a in combinations(s,p):
                    for b in combinations(t,q):
                        if (s+t)[0] not in a+b:
                            continue
                        rest=central(tuple(i for i in s if i not in a),tuple(i for i in t if i not in b))
                        for cls in blocks(p,q).values():
                            for perm,w in cls:
                                u=embed(n,perm,a+b)
                                for v,r in rest.items():
                                    out[multiply(u,v)]+=w*r
        return out

    @cache
    def moment(perm,colors):
        out=Counter()
        for a in permutations(A,colors.count(0)):
            for b in permutations(B,colors.count(1)):
                pos,neg=iter(a),iter(b)
                seq=(0,)+tuple(next(neg if c else pos) for c in colors)
                u=embed(n,perm,seq)
                rest=central(tuple(i for i in A if i not in a),tuple(i for i in B if i not in b))
                for v,w in rest.items():
                    out[multiply(u,v)]+=w
        return out

    for k in range(1,m+1):
        for j in range(h+1):
            seen=set()
            for u in permutations(range(k+1)):
                if u[k]!=0 or 1 in cycles(u):
                    continue
                for v in permutations(range(j)):
                    if 1 in cycles(v):
                        continue
                    key=cycles(u)[0],tuple(sorted(cycles(u)[1:])),tuple(sorted(cycles(v)))
                    if key in seen:
                        continue
                    seen.add(key)
                    colors=(0,)*(k-1)+(1,)*j
                    # Put the predecessor of 0 last, so deletion drops just the last index.
                    old=tuple(i if i!=k else k+j for i in range(k+1))+tuple(range(k,k+j))
                    full=embed(k+1+j,u+tuple(k+1+i for i in v),old)
                    minus=tuple(0 if i==k+j else i for i in full[:-1])
                    right=moment(full,colors+(0,)).copy()
                    left=Counter()
                    for i in A:
                        for perm,w in moment(minus,colors).items():
                            left[multiply(swap(n,i),perm)]+=w
                    special=0
                    for i in range(1,k):
                        hit=multiply(swap(k+j,i),minus)
                        special+=int(1 in cycles(hit))
                        add(right,moment(hit,colors))
                        tally["collisions"]+=1
                    assert special<=2
                    tally["collisions creating fixed points"]+=special
                    for p in range(1,m-k+2):
                        for q in range(h-j+1):
                            for r,s,w in blocks(p,q):
                                for index,l in enumerate(r):
                                    a=canon((l,)+r[:index]+r[index+1:]+s)
                                    joined=minus+tuple(k+j+i for i in a)
                                    spliced=multiply(swap(len(joined),k+j),joined)
                                    new=colors+(0,)*p+(1,)*q
                                    add(right,moment(spliced,new),l*w)
                                    tally["attachments"]+=1
                                    tally["mixed"]+=int(q>0)
                                    tally["repeated lengths"]+=int(r.count(l)>1)
                                    tally["mixed singleton"]+=int(p==q==1)
                                    if l>1:
                                        assert 1 not in cycles(spliced)
                    for perm in left.keys()|right.keys():
                        assert left[perm]==right[perm],(m,h,u,v,perm)
                    tally["permutation entries"]+=len(left.keys()|right.keys())
                    tally["recurrences"]+=1


if __name__=="__main__":
    tally=Counter()
    for m in range(1,7):
        for h in range(min(4,7-m)+1):
            test(m,h,tally)
    for key in sorted(tally):
        print(key,tally[key])
    assert min(tally.values())>0
