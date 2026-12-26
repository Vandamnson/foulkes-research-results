"""Direct Schur projector on the complete small word lists, and coefficient checks."""
from pathlib import Path
from collections import Counter
from math import gcd
from runpy import run_path
base=Path(__file__).resolve().parents[1]
diagonal=run_path(str(base/'one-deficit'/'projection.py'))['diagonal']


def first(a,N):
    assert a>=10 and 5<=N and 2*N<a
    m,r=divmod(a,N)
    d=[m]*(N-r)+[m+1]*r
    if min(r,N-r)<2:
        v=Counter(d).most_common(1)[0][0]
        i=d.index(v)
        d[i:i+2]=[v-1,v+1]
    assert 4*max(d)<=a or (a,N)==(14,5)
    assert min(d)>=max(1,max(d)-2) and sum(d)==a
    assert all(gcd(*(d[:j]+d[j+1:]))==1 for j in range(N))
    return tuple(sorted(d))


def lists(d,a,i=0,lo=0):
    if i==len(d):
        if a==0:yield ()
        return
    reps=d[i:].count(d[i])
    for h in range(lo,a//reps+1):
        for tail in lists(d,a-h,i+1,h if reps>1 else 0):yield (h,)+tail


def check(a,N):
    d=first(a,N)
    count=positive=large=0
    for h in lists(d,a):
        cols=tuple(zip(d,h))
        n=sorted(map(sum,cols),reverse=True)
        value=diagonal(cols,a)
        assert value>=0 and (value>0)==(n[0]<=a and (a%2==0 or d!=h)),(a,N,d,h)
        count+=1
        positive+=value>0
        large+=n[0]<a and n[1]+n[2]>a
    print('a N',a,N,'d',d,'tests',count,'positive',positive,'large middle pair',large)


if __name__=='__main__':
    for a in range(10,24,2):
        for N in range(5,a//2):first(a,N)
    check(14,5)
    for a in range(24,31):check(a,5)
    for a in (25,27):check(a,6)
