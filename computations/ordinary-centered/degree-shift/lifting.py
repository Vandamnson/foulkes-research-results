"""Build positive-slot kernels directly and compare with full Weyl characters."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"polarized-quotient"))
from mixed import coefficient, partitions
from singleton import multisets, minus, operators, linear_deps


def decompose(a,i,c,mu,source):
    # (donor,slots) includes the high factors in slots. Include only nonempty
    # terms, grouping the columns by support and high multiset first.
    blocks = defaultdict(list)
    for u in product(*(range(x+1) for x in mu)) if source else [(0,)*len(mu)]:
        if source and sum(u)!=i:
            continue
        for support in range(a) if source else (i,):
            for slots in multisets(support,i if source else a,minus(mu,u)):
                high = tuple(sorted(sum(x) for x in slots if sum(x)>c))
                blocks[support,high].append((u,slots))

    def column(w):
        # Raising acts on all factors. Derivatives act on the low factors
        # only. A high derivative changes the multiset of degrees above c.
        return {key:v for key,v in operators(w).items()
                if key[0]=="E" or tuple(sorted(sum(x) for x in key[3]
                                             if sum(x)>c))==high}

    stats=Counter()
    for (support,high),basis in blocks.items():
        k = support-len(high)
        size = sum(1 for _ in linear_deps((w,column(w)) for w in basis))
        stats["blocks"]+=1
        stats["columns"]+=len(basis)
        stats["dimension"]+=size
        if len(set(high))<len(high):
            stats["tied"]+=size
        if source and i in high:
            stats["another top"]+=size
        if source and size:
            assert support+1>=len(mu)+(k>=2)
        if size and not source and high:
            stats["uses high"]+=size
    return stats


def check(a,i,c,cap,height):
    stats=Counter()
    for d in range(i,cap+1):
        for mu in partitions(d,height,a*c-d):
            if mu[0]<i:
                continue
            K=coefficient(i,a,mu)-coefficient(i-1,a,mu)
            C=coefficient(a,i,mu)-coefficient(a,i-1,mu)
            left=decompose(a,i,c,mu,True)
            right=decompose(a,i,c,mu,False)
            assert left["dimension"]>=C>=0 and right["dimension"]==K>=0, (a,i,c,mu,K,C,left,right)
            stats.update({"examples":1,"C":C,"K":K,"upper":left["dimension"],
                          "upper strict":int(left["dimension"]>C),
                          "second top":left["another top"],
                          "target tied":right["tied"],"target high":right["uses high"],
                          "blocks":left["blocks"]+right["blocks"],
                          "columns":left["columns"]+right["columns"]})
    print((a,i,c,cap,height),dict(sorted(stats.items())),flush=True)


if __name__=="__main__":
    for args in ((4,5,3,7,3),(5,6,3,9,3),(6,7,3,11,3),(6,8,3,10,3),
                 (5,6,4,13,2),(6,7,4,14,2),(7,8,4,16,2)):
        check(*args)
