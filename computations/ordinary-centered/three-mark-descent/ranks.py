"""Pure products plus symmetric multilinear products at the four small inner degrees."""
from collections import Counter
from itertools import combinations_with_replacement as multisets, product
from functools import cache
from certificate import K, ordinary
from transfer import insert, PRIME as P

@cache
def distribute(I,j):
    out=Counter()
    for Y in product(range(2),repeat=len(I)):
        if sum(Y)==j:
            out[tuple(sorted(u+v for u,v in zip(I,Y)))]+=1
    return out

def lift(g,t):
    out=Counter()
    for (R,I),z in g.items():
        for j in range(4):
            for A,r in distribute(R,j).items():
                for B,u in distribute(I,t-j).items():
                    out[A,B]+=z*r*u
    return {k:v%P for k,v in out.items() if v%P}

def pure(g,J):
    return {(R,tuple(sorted(I+J))):v%P for (R,I),v in g.items() if v%P}

def test(h):
    w=(7*h-3)//2
    M=ordinary(7,h,(3,))[w]
    rows={}
    for J in multisets(range(h+1),3):
        for g in K(4,h,w-sum(J)):
            insert(rows,pure(g,J))
    r=len(rows)
    count=0
    for Y in multisets(range(8),h-3):
        for g in K(7,3,w-sum(Y)):
            for t in Y:g=lift(g,t)
            count+=1
            insert(rows,g)
        if len(rows)==M:break
    print(h,w,r,count,len(rows),M,flush=True)
    assert len(rows)==M

if __name__=='__main__':
    print("modulus",P)
    print("degree weight pure-rank tested-products combined-rank target")
    for h in range(4,8):test(h)
