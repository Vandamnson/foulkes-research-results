"""Exact Littlewood--Richardson tests via row-reading lattice words."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'common-roots'))
from cluster import parts


def shape(rows):
    return tuple(sorted((x for x in rows if x),reverse=True))


def plus(a,b):
    return tuple((x if i<len(a) else 0)+(b[i] if i<len(b) else 0)
                 for i,x in enumerate(a+(0,)*max(0,len(b)-len(a))))


@cache
def lr(outer,inner):
    assert all(i<len(outer) and r<=outer[i] for i,r in enumerate(inner))
    cells=[(i,j) for i,row in enumerate(outer)
           for j in range(row,(inner[i] if i<len(inner) else 0),-1)]
    out=Counter()
    values={}
    word=[0]*(len(outer)+1)
    def visit(index):
        if index==len(cells):
            out[tuple(x for x in word if x)]+=1
            return
        i,j=cells[index]
        lo=values.get((i-1,j),-1)+1
        hi=values.get((i,j+1),i)
        for x in range(lo,hi+1):
            if x and word[x]>=word[x-1]:continue
            values[i,j]=x
            word[x]+=1
            visit(index+1)
            word[x]-=1
            del values[i,j]
    visit(0)
    return out


def rows():
    total=pairs=0
    for n in range(19):
        for beta in parts(n):
            if 1 in beta:continue
            even=[x for x in beta if not x%2]
            odd=[x for x in beta if x%2]
            A=even[:]
            B=[]
            C=[]
            mid=even[:]
            last=even[:]
            for x,y in zip(odd[::2],odd[1::2]):
                A.append(x-1)
                B.append(y-1)
                C.append(2)
                mid.extend((x,y-2))
                last.extend((x,y))
                pairs+=1
            if len(odd)%2:
                A.append(odd[-1]-1)
                mid.append(odd[-1]-1)
                last.append(odd[-1]-1)
            assert all(x%2==0 for x in A+B+C)
            assert lr(shape(mid),shape(A))[shape(B)]
            assert lr(shape(last),shape(mid))[shape(C)]
            assert lr(beta,shape(last))[(1,) if len(odd)%2 else ()]
            total+=1
    print('base partitions',total,'paired odd rows',pairs)


def shifted():
    count=equal=strict=0
    for n in range(9):
        for nu in parts(n):
            for size in range(n+1):
                for rho in parts(size):
                    if not all(i<len(nu) and x<=nu[i] for i,x in enumerate(rho)):continue
                    v=lr(nu,rho)
                    for eta in [(2,)*len(nu)+(1,1),(4,3,2,1),(3,2,2),(5,4,2,2,1),(3,1)]:
                        w=lr(plus(nu,eta),plus(rho,eta))
                        assert not v-w
                        if eta==(2,)*len(nu)+(1,1):
                            assert v==w
                            equal+=1
                        strict+=int(w!=v)
                        count+=1
    print('skew restorations',count,'constant shifts',equal,'strict increases',strict)


def hooks():
    count=joins=0
    for K in range(1,4):
        for h in range(1,5):
            for base in product((2,3),repeat=h):
                for quotas in product(range(4),repeat=h):
                    z=list(base)
                    prev=shape(z)
                    for slot in range(max(quotas,default=0)):
                        j=2+2*(slot%K)
                        c=0
                        for i,r in enumerate(quotas):
                            if r>slot:
                                z[i]+=j-1
                                z.append(1)
                                c+=1
                        after=shape(z)
                        assert lr(after,prev)[(j,)*c],(after,prev,j,c)
                        prev=after
                        joins+=1
                    assert prev.count(1)==sum(quotas)
                    count+=1
    print('hook assignments',count,'rectangular slot products',joins)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    rows()
    shifted()
    hooks()

