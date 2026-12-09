"""Calculate complete row-to-column orbit matrices of content v^2.
Entries count distinct words in each specified row with a given multiset of columns.
The matrix differs from the canonical map only by invertible diagonal scalings.
"""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, permutations, product, groupby
from functools import lru_cache

def basis(a,b):
    words=list(combinations_with_replacement('vxy',b))
    two=[]; split=[]
    for w in combinations_with_replacement(words,a):
        prof=sorted(row.count('v') for row in w)
        if sum(prof)==2:
            (two if prof[-1]==2 else split).append(w)
    return two,split

@lru_cache(None)
def perms(row):
    return tuple(sorted(set(permutations(row))))
def image(w):
    out=Counter()
    # Global permutations of the columns do not change the output.
    # Fix the first row and divide each source column by its orbit size.
    for rows in product((w[0],),*(perms(t) for t in w[1:])):
        out[tuple(sorted(tuple(sorted(col)) for col in zip(*rows)))]+=1
    return out

def rank(cols,rows,p=1009):
    pivots={}
    for col in cols:
        v=[col[t]%p for t in rows]
        for i,c in enumerate(v):
            if not c: continue
            if i not in pivots:
                inv=pow(c,-1,p)
                pivots[i]=[(x*inv)%p for x in v]
                break
            w=pivots[i]
            for k in range(i,len(v)):
                v[k]=(v[k]-c*w[k])%p
    return len(pivots)
if __name__=='__main__':
    a,b=3,4
    A,B=basis(a,b); C,D=basis(b,a)
    X,Y=([image(w) for w in block] for block in (A,B))
    assert all(set(z)<=set(D) for z in X)
    assert all(set(z)<=set(C+D) for z in Y)
    print('dims',len(A),len(B),len(C),len(D))
    print('mod 1009 ranks of A->C, A->D, B->C, B->D and combined')
    ranks=[rank(X,C),rank(X,D),rank(Y,C),rank(Y,D),rank(X+Y,C+D)]
    print(ranks)
    assert ranks[:3]==[0,45,40] and ranks[-1]==95
