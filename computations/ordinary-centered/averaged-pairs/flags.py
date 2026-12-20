"""Direct highest vectors, products, and rank bounds in Averaging.md.
Exact integer elimination. Only standard-library Python is used.
"""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from math import gcd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'sum-bound'))
from characters import normal, orbits, partitions

assert __debug__


@cache
def signs(h):
    return tuple((t, (-1)**sum(x > y for j,x in enumerate(t) for y in t[j+1:]))
                 for t in permutations(range(h)))


@cache
def coeff(n, m, w):
    if min(w)<0 or tuple(sorted(w, reverse=True))!=w or sum(w)!=n*m:
        return 0
    if sum(w)==0:
        return 1
    if len(normal(w))>n:
        return 0
    ans = 0
    for perm, sign in signs(len(w)):
        v = tuple(x-i+j for i,(x,j) in enumerate(zip(w, perm)))
        if min(v)<0:
            continue
        row = orbits(normal(v), m, m)
        if n<len(row):
            ans += sign*row[n]
    assert ans>=0
    return ans


def sub(u,v):
    return tuple(x-y for x,y in zip(u,v))


def add(u,v):
    return tuple(x+y for x,y in zip(u,v))


@cache
def monomials(d,h):
    if h==1:
        return ((d,),)
    return tuple((i,)+t for i in range(d,-1,-1) for t in monomials(d-i,h-1))


def basis(n,d,w,start=0):
    if min(w)<0:
        return
    if n==0:
        if not any(w):
            yield ()
        return
    seq = monomials(d,len(w))
    for j in range(start,len(seq)):
        for tail in basis(n-1,d,sub(w,seq[j]),j):
            yield (seq[j],)+tail


def raising(c):
    row = Counter()
    for pos,v in enumerate(c):
        for i,x in enumerate(v[1:]):
            if x:
                u = list(v)
                u[i+1] -= 1
                u[i] += 1
                z = c[:pos]+(tuple(u),)+c[pos+1:]
                row[i,z[0],tuple(sorted(z[1:],reverse=True))] += x
    return row


@cache
def words(g):
    return tuple(permutations(tuple(j for j,t in enumerate(g) for _ in range(t))))


def multiply(c, side):
    if side=='Y':
        return {tuple(sorted(c,reverse=True)):1}
    out = Counter()
    for w in words(c[0]):
        p = []
        for v,i in zip(c[1:],w):
            v = list(v)
            v[i] += 1
            p.append(tuple(v))
        out[tuple(sorted(p,reverse=True))] += 1
    return out  # a! times rowwise multiplication, same scale for all monomials


def combine(u,x,v,y):
    t = {i:c*x for i,c in u.items()}
    for i,c in v.items():
        t[i] = t.get(i,0)+y*c
    return {i:c for i,c in t.items() if c}


def reduce_column(pivots,v,img=None):
    """Integer elimination preserving the corresponding product column."""
    c = {} if img is None else img
    while v:
        i = max(v)
        if i not in pivots:
            pivots[i] = v,c
            return None
        u,d = pivots[i]
        x,y = u[i],-v[i]
        v,c = combine(v,x,u,y),combine(c,x,d,y)
        g = gcd(*v.values(),*c.values())
        if g>1:
            v = {j:t//g for j,t in v.items()}
            c = {j:t//g for j,t in c.items()}
    return c


def mult(side,a,b,w):
    if b<0:
        return 0
    return coeff(a,b,w) if side=='X' else coeff(b,a,w)


def horizontal(w,g):
    return all(x-t>=y for x,t,y in zip(w,g,w[1:]+(0,)))


@cache
def flag(side,a,b,w,limit):
    """Returns cumulative ranks before the first column and after each one."""
    seq = monomials(a,len(w))
    if not limit:
        return (0,)
    n,d = (a,b-1) if side=='X' else (b-1,a)
    ker,im = {},{}
    ranks = [0]
    for g in seq[:limit]:
        m = sub(w,g)
        before = len(ker)
        count = 0
        for s in basis(n,d,m):
            c = (g,)+s
            count += 1
            z = reduce_column(ker,raising(c),multiply(c,side))
            if z:
                reduce_column(im,z)
        assert count-len(ker)+before == (mult(side,a,b-1,m) if horizontal(w,g) else 0)
        ranks.append(len(im))
    if limit==len(seq) and b>=a:
        assert ranks[-1]==mult(side,a,b,w)
    return tuple(ranks)


def kostant(side,a,b,w):
    h = len(w)
    u = tuple(x+h-1-i for i,x in enumerate(w))
    if len(set(u))<h:
        return -1,0
    v = tuple(x-h+1+i for i,x in enumerate(sorted(u,reverse=True)))
    return sum(x<y for i,x in enumerate(u) for y in u[i+1:]),mult(side,a,b,v)


def error(side,a,b,w,earlier):
    h = len(w)
    rmax = 2 if side=='X' else min(b-1,1+h*(h-1)//2)
    n = b if side=='X' else b-1
    ans = 0
    for r in range(2,min(rmax,len(earlier))+1):
        for cols in combinations(earlier,r):
            wt = sub(w,tuple(map(sum,zip(*cols))))
            j,c = kostant(side,a,n-r,wt)
            if j==r-1:
                ans += c
    return ans


def audit(a,b,w):
    seq = monomials(a,len(w))
    rs = {s:flag(s,a,b,w,len(seq)) for s in 'XY'}
    stats = Counter()
    rows = []
    for i,g in enumerate(seq):
        if not horizontal(w,g):
            continue
        mu = sub(w,g)
        item = []
        for s in 'XY':
            t = rs[s][i+1]-rs[s][i]
            m = mult(s,a,b-1,mu)
            prev = flag(s,a,b-1,mu,i)[-1]
            q = m-prev
            e = error(s,a,b,w if s=='X' else mu,seq[:i])
            if i and horizontal(sub(w,seq[0]),g):
                assert t<=m-mult(s,a,b-2,sub(mu,seq[0])),(a,b,w,g,s,t,m,q,e)
            if i<2:
                assert t==q
            if s=='X':
                assert t<=q+e,(a,b,w,g,s,t,q,e)
            else:
                assert t>=q-e,(a,b,w,g,s,t,q,e)
            item.extend([t,q,e])
        tx,qx,ex,ty,qy,ey = item
        rows.append((g,*item))
        stats['strips'] += 1
        stats['rank'] += min(tx,ty)
        stats['deficit'] += max(0,tx-ty)
        stats['first two'] += (i<=1)*min(tx,ty)
        stats['upper lost'] += tx>qx
        stats['lower lost'] += ty<qy
    assert stats['rank']+stats['deficit']==rs['X'][-1]
    return stats,rows


def run():
    for a,b,h in [(2,3,2),(3,4,2),(3,5,2),(4,5,2),(4,6,2),(5,6,2),(3,4,3),(3,5,3),(3,6,3)]:
        stats = Counter()
        failed = None
        for w in partitions(a*b,h):
            if len(w)!=h:
                continue
            res,rows = audit(a,b,w)
            stats.update(res)
            stats['weights'] += 1
            if res['deficit'] and failed is None:
                failed = w,[(g,x,y) for g,x,_,_,y,_,_ in rows if x>y]
        print((a,b,h),dict(stats),flush=True)
        if failed:
            print('  first local shortfall',failed)
    for a,b,w in [(4,6,(12,12)),(4,5,(12,6,2)),(4,5,(11,6,3)),(4,5,(10,7,3))]:
        result,rows = audit(a,b,w)
        if (a,b,w)==(4,6,(12,12)):
            assert rows==[((0,4),2,0,4,2,0,1)]
            assert all(mult(s,4,4,(8,8))==1 for s in 'XY')
        print((a,b,w),dict(result))
        print('  gamma   tX qX eX tY qY eY')
        for g,*row in rows:
            print(g,*row)


if __name__=='__main__':
    run()
