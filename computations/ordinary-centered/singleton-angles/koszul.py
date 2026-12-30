"""Direct checks of the two Koszul complexes in Koszul.md on highest spaces.

The degree-one differential for the powers is checked against all degree-two
relations. The other resolution is tested by the compressed commutator
matrix, using exact arithmetic in the factorial metric.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from angles import check_psd, dot, highest, rank, transfer

assert __debug__


def block_shape(t,xs,c,places,power=1):
    return (t+sum(c)+power*len(places),)+tuple(
        x-v-power*(k in places) for k,(x,v) in enumerate(zip(xs,c),1))


def check(i,xs,r,H,tail):
    t=i-r
    m=len(xs)
    M=i+H
    mu=(M,)+tail
    assert sum(mu)==t+sum(xs) and min(xs)>=r>=2
    R=r+H
    b=Q(R-1,r-1)
    gap=M-((2*b-1)*(R+m-2)+2*b*(max(xs)-1))
    assert gap>0
    b+=gap/(4*(R+m+max(xs)))
    assert (2*b-1)*(R+m-2)+2*b*(max(xs)-1)<M
    inds=range(1,m+1)
    zero=(0,)*m
    images=[]
    for j in inds:
        for f in highest(block_shape(t,xs,zero,[j],r),mu):
            images.append(transfer(f,j,0,r))
    relations=[]
    if H>=r:
        for j,k in combinations(inds,2):
            for f in highest(block_shape(t,xs,zero,[j,k],r),mu):
                u=transfer(f,k,0,r)
                v=transfer(f,j,0,r)
                assert transfer(u,j,0,r)==transfer(v,k,0,r)
                rel={(j,y):w for y,w in u.items()}
                rel.update({(k,y):-w for y,w in v.items()})
                relations.append(rel)
    n=rank(images)
    d=rank(relations)
    assert n+d==len(images) and n>0
    assert (d==0)==(H<r)
    blocks=0
    cols=0
    for c in product(range(r),repeat=m):
        if sum(c)>R-1:
            continue
        basis=[(j,v) for j in inds for v in highest(block_shape(t,xs,c,[j]),mu)]
        if not basis:
            continue
        out=[]
        for k,v in basis:
            col={}
            for j in inds:
                if j!=k:
                    col[j]=transfer(v,k,j,1)
                else:
                    col[j]={x:(t+sum(c)+1+b*(r-1-2*c[k-1])-xs[k-1]+c[k-1]+1)*z
                            for x,z in v.items()}
            out.append(col)
        gram=[[dot(v,col[j]) for col in out] for j,v in basis]
        check_psd(gram,strict=True)
        blocks+=1
        cols+=len(basis)
    print("i,xs,r,H",i,xs,r,H,"image/source",n,len(images),
          "pair relations",d,"positive blocks",blocks,"columns",cols)
    return blocks,cols,d


if __name__=="__main__":
    cases=((26,(3,3),2,1,(3,)),
           (36,(3,4,4),2,1,(7,1)),
           (40,(4,4),2,2,(4,)),
           (47,(4,4,4),2,2,(8,)),
           (47,(4,4,5),3,2,(8,)),
           (54,(4,4,4),3,3,(6,)))
    results=[check(*data) for data in cases]
    print("Total positive blocks, columns and pair relations",*map(sum,zip(*results)))
