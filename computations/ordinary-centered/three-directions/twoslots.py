"""Test the two uses of symmetry at the last transfer in Section 7."""
from itertools import product, combinations
from math import prod
from directions import rank, exterior_insert


def move(a):
    # Singleton positions already alternated. Fix L=x. The complement
    # of x U_(a-1) in U_a is the last basis vector.
    cols=[]
    for I in combinations(range(a+1),2):
        for J in combinations(range(a),3):
            c={}
            for i,x in enumerate(J):
                s,K=exterior_insert(x,I)
                if s:
                    c[K,J[:i]+J[i+1:]]=s*(-1)**i
            cols.append(c)
    assert rank(cols)==len(cols)
    print('move',a,'columns and rank',len(cols))


def check(E,k,weight):
    # In the first k labelled factors test alternation of every triple.
    m=len(E)
    assert min(E)>=m-(k+1)//2 and E[:k]==(m-1,)*k
    cols=[]
    joined=[]
    for I in product(*(range(e+1) for e in E)):
        if sum(I)!=weight:
            continue
        choices=[[(i,e-i),(i-1,i)] for i,e in zip(I,E)]
        C={}
        for word in product(*choices):
            vals, mult=zip(*word)
            t=prod(mult)
            if t:
                # Receiver degree in y is fixed by weight and vals.
                C[('derivative',vals)]=t
        cols.append(C)
        copy=C.copy()
        for J in combinations(range(k),3):
            L=tuple(I[i] for i in J)
            if len(set(L))!=3:
                continue
            sign=(-1)**sum(v>w for v,w in combinations(L,2))
            out=tuple(x for i,x in enumerate(I) if i not in J)
            copy[('alternation',J,tuple(sorted(L)),out)]=sign
        joined.append(copy)
    r=rank(cols)
    # Eliminate the transfer rows first. The remaining triple rows
    # must remove the entire kernel.
    r2=rank([{(0 if q[0]=='derivative' else 1,q):t for q,t in c.items()} for c in joined])
    print('degrees',E,'singletons',k,'weight',weight,'columns',len(cols),
          'nullities',len(cols)-r,len(cols)-r2)
    assert r2==len(cols)


if __name__=='__main__':
    for a in (6,8,10):
        move(a)
    for t in range(4,7):
        check((3,3,3,3),4,t)
        check((3,3,3,2),3,t)
    check((4,4,4,4,3),4,9)
    check((4,4,4,4,4),5,10)
    check((5,5,5,5,5,3),5,8)
