"""Dual test in Detection §5 by direct monomial expansion, with weight counts."""
from collections import Counter,defaultdict
from itertools import combinations_with_replacement,product
from functools import cache
from math import comb,prod
from detect import Eliminate,P

@cache
def exps(d,m):
    if m==1:return ((d,),)
    return tuple((i,)+v for i in range(d+1) for v in exps(d-i,m-1))

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))

def key(x,y,z):
    return (x,y,z) if y<=z else (x,z,y)

def basis(l,m):
    for x in exps(3,m):
        for y,z in combinations_with_replacement(exps(l,m),2):yield x,y,z

def kernel(l,m):
    # Columns are symmetrizations of x^a y^b z^c, including both
    # terms even if b=c. Restricting y=x gives an unsigned edge.
    piv={}
    for mon in basis(l,m):
        x,y,z=mon
        col=Counter(((add(x,y),z),(add(x,z),y)))
        rel={mon:1}
        while col:
            t=max(col)
            s=col[t]
            if t not in piv:
                inv=pow(s,-1,P)
                piv[t]=({j:k*inv%P for j,k in col.items()},
                        {j:k*inv%P for j,k in rel.items()})
                break
            for a,b in zip((col,rel),piv[t]):
                for j,k in b.items():
                    w=(a.get(j,0)-s*k)%P
                    if w:a[j]=w
                    else:a.pop(j,None)
        else:
            yield rel
    assert len(piv)==len(exps(l+3,m))*len(exps(l,m))

@cache
def quartics(m):
    pieces=defaultdict(list)
    for i,j in product(exps(2,m),repeat=2):
        q=add(i,j)
        pieces[q].append((i,j,prod(comb(a,b) for a,b in zip(q,i))))
    return tuple(pieces.values())

def check(h,m):
    A=Eliminate()
    cols=0
    for rel in kernel(h-2,m):
        for g in quartics(m):
            col=Counter()
            for (x,y,z),v in rel.items():
                for i,j,c in g:
                    col[key(x,add(y,i),add(z,j))]+=v*c
            out=Counter()
            for (x,y,z),c in col.items():
                out[add(x,y),z]+=c
                out[add(x,z),y]+=c
            assert all(k%P==0 for k in out.values())
            A.add(col)
            cols+=1
    count=sum(1 for _ in kernel(h,m))
    assert count==len(A.rows)
    print(h,m,sum(1 for _ in basis(h,m)),count,cols,len(A.rows),flush=True)

if __name__=='__main__':
    print('prime',P)
    print('h letters ambient diagonal-kernel products span')
    for m in (2,3):
        for h in range(6,13 if m==2 else 10):check(h,m)
