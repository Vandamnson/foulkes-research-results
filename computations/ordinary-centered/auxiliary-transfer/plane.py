"""Small independent tests of the projection in Lemma 3 and the family."""
from itertools import product
from collections import defaultdict, Counter
from math import prod
from kernel import rank, vectors, move

def allowed(mon,k,l,d):
    one=sorted((sum(w[1:]) for w in mon),reverse=True)
    two=sorted((sum(w[2:]) for w in mon),reverse=True)
    return (sum(one[:k])<k*(d-l+1)-k*(k-1)//2 and
            sum(two[:l])<l*(d-k-l+2))

def column(mon,cap):
    d=len(mon[0])
    x={}
    for v in product(*[[j for j,t in enumerate(w) if t] for w in mon]):
        counts=tuple(v.count(j) for j in range(d))
        if sum(counts[2:])<=cap:
            old=tuple(move(w,j,-1) for w,j in zip(mon,v))
            x[tuple(-r for r in counts),old]=prod(w[j] for w,j in zip(mon,v))
    return x

def test(dims,degrees,k,l):
    d=min(degrees)
    assert len(degrees)>=k+l-1 and k+2*(l-1)<=d
    groups=defaultdict(list)
    for mon in product(*(vectors(dims,n) for n in degrees)):
        if allowed(mon,k,l,d):
            groups[tuple(map(sum,zip(*mon)))].append(mon)
    defects=0
    for w,data in groups.items():
        assert rank(column(m,l-1) for m in data)==len(data),(degrees,k,l,w)
        if l>1:
            defects+=len(data)-rank(column(m,l-2) for m in data)
    c=sum(map(len,groups.values()))
    print(dims,degrees,k,l,len(groups),c,defects,flush=True)
    return Counter(tests=1,weight_matrices=len(groups),columns=c,one_less_defect=defects)

def main():
    print("alphabet degrees k l weights columns defect-with-one-less")
    totals=Counter()
    for dim,degs in [(3,(2,2,3)),(3,(3,3,3,3)),(3,(4,4,5)),(3,(5,5,5)),
                     (3,(6,6,6,6)),(4,(3,3,4)),(4,(4,5,4))]:
        for l in range(1,4):
            for k in range(1,5):
                if k+l-1<=len(degs) and k+2*(l-1)<=min(degs):
                    if len(degs)==4 and min(degs)>4 and (k,l)!=(2,3):
                        continue
                    totals+=test(dim,degs,k,l)
    print(dict(totals))
    assert totals["one_less_defect"]>0
    print("All checks passed.")
if __name__=="__main__":
    main()
