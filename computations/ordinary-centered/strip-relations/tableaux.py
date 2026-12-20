"""Two-strip exchanges and exact higher projections on skew tableaux."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'averaged-pairs'))
from flags import (add, sub, monomials, mult, horizontal, flag, reduce_column,
                   signs, partitions)

assert __debug__


@cache
def previous(a,lam):
    return tuple(sub(lam,g) for g in monomials(a,len(lam)) if horizontal(lam,g))


@cache
def paths(a,lam,r):
    if r==0:
        return ((),)
    return tuple((mu,)+p for mu in previous(a,lam) for p in paths(a,mu,r-1))


def flip(lam,mu,nu):
    """Bender-Knuth exchange, with the sign from two-box columns."""
    c = tuple(max(0,u-v) for u,v in zip(lam[1:]+(0,),nu))
    singles = sub(sub(mu,nu),c)
    return sub(lam,add(singles,(0,)+c[:-1])),(-1)**sum(c)


def bad(lam,mu,nu):
    alt,s = flip(lam,mu,nu)
    return alt<mu or alt==mu and s==-1


def columns(lam,path):
    """Skew semistandard tableau stored as (first row, consecutive letters)."""
    rows = [list() for _ in lam]
    inner = path[-1]
    for i,(u,v) in enumerate(zip(path[::-1],(lam,*path[:-1])[::-1])):
        for j,d in enumerate(sub(v,u)):
            rows[j].extend([i]*d)
    result = []
    for col in range(lam[0]):
        pairs = [(j,row[col-inner[j]]) for j,row in enumerate(rows)
                 if inner[j]<=col<lam[j]]
        if pairs:
            result.append((pairs[0][0],tuple(x for _,x in pairs)))
    return tuple(result)


def polynomial(cols,h,order):
    """Evaluate the initial letters at the identity and permute the late ones."""
    r = len(order)
    v = {(0,)*(r*h):1}
    for j,letters in cols:
        t = Counter()
        for perm,sign in signs(len(letters)):
            idx = [(j+i)*r+order[letters[u]] for i,u in enumerate(perm)]
            for m,c in v.items():
                z = list(m)
                for k in idx:
                    z[k] += 1
                t[tuple(z)] += sign*c
        v = {k:c for k,c in t.items() if c}
    return v


@cache
def straight(lam,path):
    return polynomial(columns(lam,path),len(lam),tuple(range(len(path))))


def project(lam,path,negative):
    res = Counter()
    cols = columns(lam,path)
    for perm,sgn in signs(len(path)):
        p = polynomial(cols,len(lam),perm)
        for m,c in p.items():
            res[m] += (sgn if negative else 1)*c
    return {k:v for k,v in res.items() if v}


@cache
def pivots(a,lam,r,negative):
    """Symmetric quotient pivots, or leading paths of the alternating subspace."""
    order = paths(a,lam,r)
    blocks = {}
    good = set()
    bank = {}
    if negative:
        for p in order:
            u = straight(lam,p)
            lead = max(u)
            assert u[lead]==1 and (p[-1],lead) not in bank
            bank[p[-1],lead] = (p,u)
    for p in order:
        z = project(lam,p,negative)
        if negative:
            # Record actual path coordinates. The tableau basis need not be
            # orthogonal, so reverse column elimination on project() is unsafe.
            coords = {}
            while z:
                k = max(z)
                q,u = bank[p[-1],k]
                c = coords[q] = z[k]
                for m,v in u.items():
                    t = z.get(m,0)-c*v
                    if t:
                        z[m] = t
                    else:
                        z.pop(m,None)
            z = coords
        if reduce_column(blocks.setdefault(p[-1],{}),z) is None and not negative:
            good.add(p)
    if negative:
        for block in blocks.values():
            good.update(block)
    return frozenset(good)


@cache
def steps(side,a,n,lam):
    if not mult(side,a,n,lam):
        return Counter()
    seq = monomials(a,len(lam))
    r = flag(side,a,n,lam,len(seq))
    return Counter({sub(lam,g):r[i+1]-r[i]
                    for i,g in enumerate(seq) if r[i+1]>r[i]})


def pair_cap(side,a,b,lam,mu):
    ranks = steps(side,a,b-1,mu)
    return mult(side,a,b-1,mu)-sum(c for nu,c in ranks.items() if bad(lam,mu,nu))


def excess(side,a,b,lam,mu):
    return pair_cap(side,a,b,lam,mu)-steps(side,a,b,lam)[mu]


if __name__=='__main__':
    for a,b,h in [(2,3,3),(3,4,3),(4,4,3),(3,4,4)]:
        stats = Counter()
        for lam in partitions(a*b,h):
            if len(lam)!=h:
                continue
            stats['endpoints'] += 1
            pp = paths(a,lam,2)
            for mu,nu in pp:
                alt,s = flip(lam,mu,nu)
                assert flip(lam,alt,nu)==(mu,s)
                assert polynomial(columns(lam,(mu,nu)),h,(1,0))=={
                    k:s*v for k,v in straight(lam,(alt,nu)).items()}
            minus = pivots(a,lam,2,True)
            plus = pivots(a,lam,2,False)
            assert minus=={p for p in pp if bad(lam,*p)}
            assert plus==set(pp)-minus
            stats['pairs'] += len(pp)
            triples = paths(a,lam,3)
            both = {(m,n,x) for m,n,x in triples if bad(lam,m,n) and bad(m,n,x)}
            sg = pivots(a,lam,3,True)
            sy = pivots(a,lam,3,False)
            assert sg<=both
            assert all(not bad(lam,m,n) and not bad(m,n,x) for m,n,x in sy)
            stats['triples'] += len(triples)
            stats['double'] += len(both)
            stats['sign'] += len(sg)
            stats['trivial'] += len(sy)
        print((a,b,h),dict(stats),flush=True)
