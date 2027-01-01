"""Varying residual degrees in Small.md and scalar multiplicities at K=10D."""
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'growing-row-sum'))
from scalar import ideal, principal, partitions

assert __debug__


def choices(t):
    return sum((t-3*i)//2+1 for i in range(t//3+1))


def check_code(D):
    # At a larger X the separate parity progressions can only increase.
    X = 10*D - min(2*D,D*(D+1)//2)
    bound = 1
    supplied = count = 0
    for y in range(D-1):
        m0 = 2*y+2 if y else 3
        for a in range(y+1):
            for alpha in partitions(a,a):
                if 1 in alpha:
                    continue
                for beta in partitions(y-a,y-a):
                    eta = sorted([2*b+1 for b in alpha]+[2*b+2 for b in beta])
                    assert not eta or 4<=eta[0]<=eta[-1]<=2*y+2
                    assert sum(eta)<=4*y
                    assert tuple((x-1)//2 for x in reversed(eta) if x%2) == alpha
                    assert tuple((x-2)//2 for x in reversed(eta) if not x%2) == beta
                    T = X-2*m0-1-sum(eta)
                    p = min(choices(T),choices(T+1))
                    weight = D-y if D>2 else 1
                    assert p>=3*(weight+(not y))
                    bound += weight
                    supplied += p
                    count += 1
    assert supplied>=3*bound
    return count,bound,supplied


def check_scalars(D):
    K = 10*D
    E,N = K-D,K+D
    bound = check_code(D)[1]

    @cache
    def costs(shape):
        c = sum(shape)
        src,s = principal((N-c,)+shape,K)
        nxt,n = principal((N+1-c,)+shape,K)
        if not src:
            return 0,None,()
        return src[K-1]-ideal(src,s,K,2*K+2-D,False),nxt,n

    count = deficits = companions = 0
    for e in range(1,E):
        bad = (1,)*e if e*(e+1)<=4*D else None
        for c in range(min(e,D)+1):
            if D>6 and c+1<e<E-1:
                continue
            for shape in partitions(c,c):
                src,nxt,n = costs(shape)
                net = src-(ideal(nxt,n,K,K+e+1,True) if nxt else 0)
                count += 1
                if net<0:
                    assert shape==bad and -net<=bound
                    deficits += 1
                if bad and shape!=bad and (c==e or shape==(1,)*(e-1)):
                    assert net>=2*bound
                    companions += 1
    return count,deficits,companions


if __name__=='__main__':
    print("D pairs bound min-supply comparisons deficits companions")
    for D in range(2,11):
        print(D,*check_code(D),*check_scalars(D),flush=True)
    print("D pairs bound min-supply")
    for D in (12,15,18,22):
        print(D,*check_code(D),flush=True)
