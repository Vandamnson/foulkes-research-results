"""Compute the joint Laplacian kernel directly on words, over the rationals."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'rectangular-labels'))
from cycle import alpha
assert __debug__


def words(n,d,r,p,k,eps):
    modes=[(l,x+y) for l in range(k+1) for x in alpha(d+l,r) for y in alpha(l,p)]
    def build(prefix,i,left):
        if len(prefix)==n:
            yield prefix
            return
        for j in range(i,len(modes)):
            l,letter=modes[j]
            if l>left: break
            yield from build(prefix+(letter,),j+(eps==-1),left-l)
    yield from build((),0,k)


def contractions(word,r,p,eps):
    column=Counter()
    for t,letter in enumerate(word):
        for i,j in product(range(r),range(r,r+p)):
            value=letter[i]*letter[j]
            if value==0: continue
            v=list(letter)
            v[i]-=1
            v[j]-=1
            moved=word[:t]+(tuple(v),)+word[t+1:]
            if eps==-1:
                if len(set(moved))<len(word): continue
                value*=(-1)**sum((sum(a[r:]),a)>(sum(b[r:]),b)
                                 for l,a in enumerate(moved) for b in moved[l+1:])
            column[i,j,tuple(sorted(moved,key=lambda a:(sum(a[r:]),a)))]+=Q(value)
    return {i:c for i,c in column.items() if c}


def rank(columns):
    pivots={}
    for col in columns:
        while col:
            i=min(col)
            c=col[i]
            if i not in pivots:
                pivots[i]={k:q/c for k,q in col.items()}
                break
            for k,q in pivots[i].items():
                v=col.get(k,0)-q*c
                if v: col[k]=v
                else: col.pop(k,None)
    return len(pivots)


def trial(n,d,r,p,k,eps):
    spaces=defaultdict(list)
    for word in words(n,d,r,p,k,eps):
        spaces[tuple(map(sum,zip(*word)))].append(word)
    raw=Counter({w:len(basis) for w,basis in spaces.items()})
    expected=raw.copy()
    for i,j in product(range(r),range(r,r+p)):
        for weight,mult in list(expected.items()):
            if sum(weight[r:])==k or not mult: continue
            v=list(weight)
            v[i]+=1
            v[j]+=1
            expected[tuple(v)]-=mult
    actual={}
    for weight,basis in spaces.items():
        actual[weight]=len(basis)-rank(contractions(word,r,p,eps) for word in basis)
    assert all(actual.get(w,0)==expected[w] for w in set(actual)|set(expected))
    return len(set(actual)|set(expected)),sum(raw.values()),sum(actual.values())


if __name__=='__main__':
    for eps in (1,-1):
        rows=[]
        for r,p in [(2,1),(2,2),(3,1),(3,2)]:
            for n in [r+p-1,r+p]:
                for d in range(3):
                    if r==3 and d==2 and p==2: continue
                    rows.append(trial(n,d,r,p,2,eps))
        counts=tuple(map(sum,zip(*rows)))
        print('Sign %+d. %d cases, %d weight checks, %d words, %d harmonic dimensions.'%
              (eps,len(rows),*counts))

