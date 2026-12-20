"""Two independent ranks for the labeled interpolation problem in each weight."""
from collections import Counter
from functools import cache
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"gradient-lift"))
from staircase import words, balanced, add, rank as modrank
from three import rank as exactrank
assert __debug__


def merge(i,j,M):
    return M[:i]+(add(M[i],M[j]),)+M[i+1:j]+M[j+1:]


def boundary(i,M):
    col = {}
    for j in range(len(M)):
        if i==j:
            continue
        p,q = sorted((i,j))
        col[p,q,merge(p,q,M)] = 1 if i<j else -1
    return col


@cache
def polar(beta):
    seq = tuple(i for i,c in enumerate(beta) for _ in range(c))
    unit = tuple(tuple(int(i==j) for j in range(len(beta))) for i in range(len(beta)))
    return tuple(tuple(unit[j] for j in perm) for perm in sorted(set(permutations(seq))))


def evaluation(beta,M):
    # Use the symmetric tensor with a one for every distinct ordering.
    col = Counter()
    for seq in polar(beta):
        for i in range(len(M)):
            sub = seq[:i]+((0,)*len(beta),)+seq[i:]
            N = tuple(add(f,u) for f,u in zip(M,sub))
            col[i,N] += 1
    return col


def check(t,wt,expected=0,modular=False):
    k = len(t)-1
    bdy = {}
    for i in range(k+1):
        d = tuple(j!=i for j in range(k+1))
        for M in words(add(t,d),wt):
            bdy[i,M] = boundary(i,M)
    def images():
        for beta,*ms in words((k,)+t,wt):
            col = evaluation(beta,tuple(ms))
            c = Counter()
            for row,v in col.items():
                for g,w in bdy[row].items():
                    c[g] += v*w
            assert all(n==0 for n in c.values())
            yield col
    rank = modrank if modular else exactrank
    im = rank(images())
    dif = rank(bdy.values())
    gap = len(bdy)-dif-im
    print(t,wt,"mod 10009" if modular else "rational",
          "tuple size",len(bdy),"evaluation",im,"difference",dif,"gap",gap,flush=True)
    assert gap>=0
    assert gap==expected
    return gap


if __name__=="__main__":
    for t,h,gap in [((0,0),2,0),((1,1),2,0),((1,1,1),3,1),((2,2,2),3,0),
                    ((1,1,1,1),3,15),((2,2,2,2),3,23),((3,3,3,3),2,0),
                    ((6,4,3,3),2,0),((6,6,6,6),2,0)]:
        check(t,balanced(sum(t)+len(t)-1,h),gap)
    # Theorem 2 gives a rational lower bound of one in the first weight.
    # Reducing both maps gives a matching upper bound.
    check((3,3,3,3),(5,5,5),1,True)
    check((3,3,3,3),(8,5,2),0,True)
    check((6,4,3,3),(15,2,2),0,True)
