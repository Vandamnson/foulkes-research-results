"""Test crossing roots by grouping entries with the same torus restriction."""
from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def check(family,stats):
    # Independent coefficient labels are fixed by the tested row operators.
    k=1+max(max(B) for B in family)
    classes=defaultdict(list)
    for i in range(k):
        sig=tuple(i in B for B in family)
        if min(sig)==max(sig):
            return
        classes[sig].append(i)
    tests=[[int(i==a)-int(i==C[0]) for i in range(k)]
           for C in classes.values() for a in C[1:]]
    pairs=defaultdict(list)
    for i in range(k):
        for j in range(k):
            if i!=j:
                char=tuple(w[i]-w[j] for w in tests)
                if any(char):
                    pairs[char].append((i,j))
    classes=list(map(frozenset,classes.values()))
    if not pairs:
        return
    stats["supports"]+=1
    for entries in pairs.values():
        rows=[]
        for i,j in entries:
            row=Counter()
            for A,c in family.items():
                for tag,(u,v) in enumerate(((i,j),(j,i))):
                    if v in A and u not in A:
                        B=(A-{v})|{u}
                        sign=(-1)**sum(min(u,v)<t<max(u,v) for t in A)
                        row[tag,tuple(sorted(B))]+=sign*c
            rows.append(row)
        full=rank(rows)
        for r,row in enumerate(rows):
            if not row or full==1+rank(rows[:r]+rows[r+1:]):
                continue
            for _,key in row:
                B=frozenset(key)
                split=[len(C) for C in classes if C&B and C-B]
                assert split==[2,2],(entries,B,classes)
                stats["crossing outputs"]+=1


if __name__=="__main__":
    rng=Random(8172)
    for k in range(4,10):
        stats=Counter()
        if k%2==0:
            matching={frozenset((j,j+1)):1 for j in range(0,k,2)}
            check(matching,stats)
        for _ in range(120):
            m=rng.randrange(1,k-2)
            sets=[frozenset(t) for j in range(m,k+1,2) for t in combinations(range(k),j)]
            rng.shuffle(sets)
            # Diagonal moment on the row alphabet.
            family={}
            for B in sets:
                if all(len(B)!=len(A) or len(B-A)>=2 for A in family):
                    family[B]=rng.choice((-1,1))
                if len(family)>=4:
                    break
            check(family,stats)
        if not k%2:
            assert stats["crossing outputs"]>0
        print("k",k,sorted(stats.items()))
