"""Binary multidegrees for the intersection of the two ideals in Section 4.4."""
from itertools import product,combinations
from steps import partitions
from quotient import Eliminate,P

def basis(degrees,omit,y):
    # All degree-y (second letter) products of a coefficient monomial
    # and one polarized monomial on the positions other than omit.
    slots=[i for i in range(len(degrees)) if i!=omit]
    sizes=[x-int(i!=omit) for i,x in enumerate(degrees)]
    for q in product(*(range(s+1) for s in sizes)):
        t=y-sum(q)
        if not 0<=t<=len(slots):continue
        row={}
        for used in combinations(slots,t):
            z=list(q)
            for i in used:z[i]+=1
            row[tuple(z)]=1
        yield row

def rank(rows,ind):
    a=Eliminate()
    for row in rows:a.add({ind[z]:t for z,t in row.items()})
    return len(a.rows)

def check(deg,y):
    ambient={q:i for i,q in enumerate(product(*(range(t+1) for t in deg))) if sum(q)==y}
    both=list(basis(deg,None,y))
    first=list(basis(deg,0,y))
    second=list(basis(deg,1,y))
    r=rank(both,ambient)
    left=rank(first,ambient)
    right=rank(second,ambient)
    union=rank(first+second,ambient)
    assert rank(first+both,ambient)==left and rank(second+both,ambient)==right
    assert r==left+right-union
    return len(ambient),left,right,union,r

if __name__=='__main__':
    print('r profiles weights ambient first second sum intersection')
    for r in range(5,9):
        rows=[]
        profiles=0
        for e in range(r-2):
            for tail in partitions(e,e,r):
                degrees=(1,)*(r-len(tail))+tuple(x+1 for x in tail)
                assert degrees[:3]==(1,1,1)
                profiles+=1
                for y in range((r+e)//2+1):
                    rows.append(check(degrees,y))
        print(r,profiles,len(rows),*map(sum,zip(*rows)),flush=True)
