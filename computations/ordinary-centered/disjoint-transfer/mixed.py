"""Independent profile characters and mixed-coordinate matching tests."""
from collections import Counter
from functools import cache
from itertools import product, combinations_with_replacement, permutations
from math import comb
from pathlib import Path
import random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'dual-count'))
from small import partitions, compositions, sign


@cache
def grid3(m,h):
    # Weight multiplicities in Sym^m(Sym^(h+2) C^3).
    rows=[Counter() for _ in range(m+1)]
    rows[0][0,0]=1
    for i,j,_ in compositions(h+2,3):
        for u in range(1,m+1):
            for (a,b),w in rows[u-1].items():
                rows[u][a+i,b+j] += w
    return rows[m]


def check_two():
    count = repeats = 0
    by_b = []
    for b in (8,10,12,14,16):
        total = 0
        for c in range(2,b-4):
            for nu in partitions(c,c//2,c):
                if min(nu)<2:continue
                char = Counter({(0,0):1})
                for h,m in Counter(nu).items():
                    new = Counter()
                    for (x,y),p in char.items():
                        for (u,v),q in grid3(m,h).items():
                            new[x+u,y+v] += p*q
                    char=new
                blanks=grid3(b-len(nu),0)
                ans = sum(sign(pi)*sum(w*blanks[b+pi[0]-x,b+pi[1]-1-y]
                                      for (x,y),w in char.items())
                          for pi in permutations(range(3)))
                assert ans>=1,(b,c,nu,ans)
                repeats += len(set(nu))<len(nu)
                count += 1
                total += ans
        by_b.append((b,total))
    print('gap two profile count, with repetitions',count,repeats)
    print('total contributions by b',by_b)


# Restrict the two-by-two mixed letters to sum x_i y_i^t = 0.
# Work on the open chart where the last x columns form the identity.
# This normalization can impose artificial dependencies at fixed row
# weights, so apply random invertible changes on the x rows afterwards.
prime = 1000003
rng = random.Random(39807)


def sample(a):
    p=prime
    def val():
        return rng.randrange(p)
    X=[(val(),val()) for _ in range(a-2)]
    Y=[(val(),val()) for _ in range(a-2)]
    last=[tuple(-sum(x[i]*y[j] for x,y in zip(X,Y))%p for j in range(2))
          for i in range(2)]
    X.extend(((1,0),(0,1)))
    Y.extend(last)
    u,v,w,z=[val() for _ in range(4)]
    assert (u*z-v*w)%p
    X=[((u*x+v*y)%p,(w*x+z*y)%p) for x,y in X]
    assert all(sum(x[i]*y[j] for x,y in zip(X,Y))%p==0
               for i,j in product(range(2),repeat=2))
    return X,Y


def polys(c,k):
    # Index by (h,first x degree,first y degree) at each power sum.
    # Take fixed total first-coordinate weights floor(c/2) for both.
    for nu in partitions(c,c//2,c):
        if min(nu)<2 or len(nu)<k: continue
        blocks=[]
        for h,m in Counter(nu).items():
            blocks.append(list(combinations_with_replacement(
                [(h,i,j) for i,j in product(range(h+1),repeat=2)],m)))
        for groups in product(*blocks):
            f=sum(groups,())
            if sum(x for h,x,y in f)==sum(y for h,x,y in f)==c//2:
                yield f


def evaluate(fs,k,X,Y):
    p=prime
    def ev(u,h,i):
        return u[0]**i*u[1]**(h-i)%p
    def diff(u,d,h,i):
        return ((i*d[0]*ev(u,h-1,i-1) if i else 0) +
                ((h-i)*d[1]*ev(u,h-1,i) if i<h else 0))%p
    @cache
    def factor(h,i,j):
        vals=[(0,sum(ev(x,h,i)*ev(y,h,j) for x,y in zip(X,Y))%p)]
        for l in range(k):
            u,v=2*l,2*l+1
            # E_uv = x_u d/dx_v - y_v d/dy_u
            t=diff(X[v],X[u],h,i)*ev(Y[v],h,j)-ev(X[u],h,i)*diff(Y[u],Y[v],h,j)
            vals.append((1<<l,t%p))
        return vals
    for f in fs:
        d={0:1}
        for g in f:
            q=Counter()
            for mask,x in d.items():
                for bit,y in factor(*g):
                    if bit&mask==0:
                        q[bit|mask] += x*y
            d={m:u%p for m,u in q.items()}
        yield d[(1<<k)-1]


def check_mixed():
    p=prime
    print('two positive and two negative rows, c | ranks for k=0,1,2,3')
    for c in (4,5,6):
        ranks=[]
        for k in (0,1,2,3):
            fs=list(polys(c,k))
            pivots={}
            for _ in range(len(fs)+4):
                v=list(evaluate(fs,k,*sample(16)))
                for j in range(len(v)):
                    if v[j]==0: continue
                    if j not in pivots:
                        inv=pow(v[j],-1,p)
                        pivots[j]=[(w*inv)%p for w in v]
                        break
                    v=[(x-v[j]*y)%p for x,y in zip(v,pivots[j])]
            assert len(pivots)==len(fs)
            ranks.append(len(fs))
        print(c,'|',ranks)


if __name__=='__main__':
    assert __debug__
    check_two()
    check_mixed()

