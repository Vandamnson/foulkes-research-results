"""Compute the two quotients by specialization of skew determinants."""
from collections import Counter
from pathlib import Path
import sys

from koszul import eliminate
from weights import K, TARGETS, mult, schur
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'strip-relations'))
from tableaux import previous, straight, partitions


def types(a,d,lam,mu):
    """Return free multiplicity, M_1, M_2. Use two actual restricted ranks."""
    def valid(w,r):
        if r==0:
            if w==mu:
                yield ()
            return
        for p in previous(a,w):
            if all(v>=u for v,u in zip(p,mu)):
                for nxt in valid(p,r-1):
                    yield (p,)+nxt
    alpha = (a,)+(0,)*(len(lam)-1)
    beta = (a-1,1)+(0,)*(len(lam)-2)
    full,one,two = {},{},{}
    for p in valid(lam,d):
        v = Counter()
        for k,c in straight(lam,p).items():
            slots = tuple(sorted(k[j::d] for j in range(d)))
            v[slots] += c
        v = {key:c for key,c in v.items() if c}
        eliminate(full,v)
        eliminate(one,{s:c for s,c in v.items() if alpha in s})
        eliminate(two,{s:c for s,c in v.items() if alpha in s or beta in s})
    return len(full),len(full)-len(one),len(full)-len(two)


def threshold(a,d,size,h):
    count = Counter()
    for mu in partitions(size,h):
        m = mu+(0,)*(h-len(mu))
        top = (m[0]+a,)+m[1:]
        source = schur(a,d-1,{top:1})
        free = schur(a,d,{m:1})
        kernel = 0
        for w in free.keys() | source.keys():
            f,b,c = types(a,d,w,m)
            assert free[w]==f and 0<=c<=b<=f
            assert b>=f-source[w]
            kernel += b-f+source[w]
            count['pairs'] += 1
        assert (kernel==0)==(d<=m[0]-m[1]+1)
        count['injective' if not kernel else 'singular'] += 1
    return count


if __name__=='__main__':
    print("a d size height partitions-pairs injective-generators singular-generators")
    for t in [(2,1,4,3),(2,2,4,3),(2,3,4,3),(3,2,5,3),(3,3,4,3),(2,4,3,2)]:
        c=threshold(*t)
        print(*t,c['pairs'],c['injective'],c['singular'],flush=True)
    for w,target in zip(TARGETS,[(470,466,454),(241,241,241)]):
        print(w,"generators and free, M1, M2")
        rows = []
        for m in K:
            vals = types(5,3,w,m)
            assert vals[0]==mult(5,3,w,m)
            assert vals[1]==vals[0]-mult(5,2,w,(m[0]+5,)+m[1:])
            rows.append(vals)
            print(m,*vals)
        total = tuple(map(sum,zip(*rows)))
        assert total==target
        print("total",*total)
