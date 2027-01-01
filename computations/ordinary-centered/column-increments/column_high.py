"""Finite part of the exterior comparisons for the mixed boundary.
No external packages. Run in the column-increments directory.
"""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'hook-increments'))
from hook_mixed import G, positive_difference, plus, shift, times, at

assert __debug__


def centered_difference(n,j,k):
    a=G(j,n-j)
    b=G(k,n-k)
    assert len(a)>len(b) and (len(a)-len(b))%2==0
    return plus(a,shift(b,(len(a)-len(b))//2),-1)


def high(p,h):
    """True iff p times every U_e has nonnegative multiplicities at v>=h."""
    if not p:
        return True
    assert p==p[::-1]
    if min(p)<0:
        return False
    # Need p[i]<=p[j] for 0<=i<j and i+j<=degree-h-1.
    # Prefix maxima allow all those pairs to be tested in linear time.
    limit=len(p)-h-2
    maxima=[]
    best=0
    for j in range(0,limit+1):
        i=min(j-1,limit-j)
        if i>=0 and p[j]<maxima[i]:
            return False
        best=max(best,p[j])
        maxima.append(best)
    return True


def row_times(p,r):
    z=[]
    acc=0
    for i in range(len(p)+r-1):
        acc+=at(p,i)-at(p,i-r)
        z.append(acc)
    return tuple(z)

def small():
    c=Counter()
    for n in range(3,44,2):
        for j in range(1,(n+1)//2):
            for k in range(j):
                p=centered_difference(n,j,k)
                if 2*j+1==n and k==j-1:
                    c['top pairs']+=1
                    assert min(p)>=0
                    assert high(plus(row_times(p,5),shift(p,2)),n+1),(n,j,k,'hook')
                    # For r>=degree every nonnegative-weight character
                    # gives genuine U_(r-1) times p.
                    for r in range(2,len(p)-1):
                        c['strings']+=1
                        assert high(row_times(p,r),n+1),(n,j,k,r)
                else:
                    c['other pairs']+=1
                    assert high(p,n+1),(n,j,k)
    print('exterior bound through n = 43',dict(c),flush=True)


def U(s,t,x,y):
    return plus(times(G(s+x,y),G(s,x+t)),times(G(s+y,x),G(s,y+t)),-1)


def check_pascal(bound):
    count=0
    for s in range(3,bound+1):
        for t in range(2,s):
            for x in range(bound):
                for y in range(x+1,bound+1):
                    n=x+y
                    z=plus(U(s,t,x,y),U(s,t,x,y-1),-1)
                    z=plus(z,U(s,t,x-1,y),-1)
                    z=plus(z,U(s,t,x-1,y-1))
                    p=shift(U(s-1,t,x,y),n+t)
                    r=shift(U(s,t,x-1,y-1),s+n-1)
                    assert z==plus(p,r),(s,t,x,y)
                    degree=s*(n+t)+x*y
                    assert all(positive_difference(z,i)>=0 for i in range(degree//2+1))
                    count+=1
    print('mixed q-Pascal equality and signs through',bound,count,flush=True)

if __name__=='__main__':
    small()
    check_pascal(12)
