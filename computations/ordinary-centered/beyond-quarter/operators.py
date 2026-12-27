"""Odd brackets, anticommutators, and the sign of an exterior extraction."""
from itertools import product,permutations
from collections import Counter
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'hook-rank'))
from target import determinant
assert __debug__


def act(op,term):
    kind,i,j=op
    h=list(term[:-1])
    mask=term[-1]
    z=1<<i
    sign=(-1)**((z-1)&mask).bit_count()
    if kind=='A':
        if not mask&z: return 0,term
        h[j]+=1
        mask-=z
    elif kind=='C':
        if not mask&z or not h[j]: return 0,term
        sign*=h[j]
        h[j]-=1
        mask-=z
    else:
        if mask&z or not h[j]: return 0,term
        sign*=h[j]
        h[j]-=1
        mask+=z
    return sign,tuple(h)+(mask,)


def composed(left,right,v):
    a,w=act(right,v)
    b,t=act(left,w)
    return a*b,t


def test(i,j,v):
    c=Counter()
    for a,b in ((i,j),(j,i)):
        n,w=composed(a,b,v)
        c[w]+=n
    if j[0]=='D': i,j=j,i
    if i[0]=='D' and j[0]!='D' and i[1]==j[1]:
        h=list(v)
        k=h[i[2]]
        h[i[2]]-=1
        if j[0]=='A': h[j[2]]+=1
        else:
            k*=h[j[2]]
            h[j[2]]-=1
        c[tuple(h)]-=k
    assert all(k==0 for k in c.values()),(i,j,v,c)


def expand(mat):
    # The ordered product of odd variables has the left-derivative sign
    # given by the number of remaining variables preceding the chosen one.
    state={tuple(range(len(mat))):1}
    for row in mat:
        nxt=Counter()
        for slots,k in state.items():
            for j,col in enumerate(slots):
                nxt[slots[:j]+slots[j+1:]]+=k*(-1)**j*row[col]
        state=nxt
    return state[()]


if __name__=="__main__":
    ops=[(kind,i,j) for kind,start in (('A',0),('C',4),('D',2))
                   for i in range(2) for j in range(start,start+2)]
    trials=0
    for v in product(range(3),repeat=6):
        for mask in range(4):
            if sum(v[:4])+mask.bit_count()-sum(v[4:])!=3: continue
            for a,b in product(ops,repeat=2):
                test(a,b,v+(mask,))
                trials+=1
    print("odd bracket identities",trials)
    rng=Random(371)
    good=0
    for d,u,v in ((2,1,1),(3,2,1),(2,3,3),(4,1,2)):
        n=2*(d+u+v)
        mat=[[0]*n for _ in range(n)]
        for i,j in product(range(2*d),repeat=2): mat[i][j]=rng.randint(-4,4)
        a=determinant([r[:2*d] for r in mat[:2*d]])
        for count,start,negative in ((v,2*d,True),(u,2*(d+v),False)):
            block=[[rng.randint(-7,7) for j in range(2)] for i in range(2)]
            b=determinant(block)
            a*=b**count
            if negative: a*=8*13
            for l in range(count):
                for i,j in product(range(2),repeat=2):
                    mat[start+2*l+i][start+2*l+j]=block[i][j]*((8,13)[j] if negative and l==0 else 1)
        assert expand(mat)==a
        good+=a!=0
        print("extracted",d,u,v,"degree",n,"nonzero",bool(a))
    assert good==4
