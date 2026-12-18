"""Test joint independence modulo the actual capped linear relations."""
from functools import cache
from itertools import product
from collections import Counter
from math import comb
from increments import cutoff,atoms,ordinary,weight

P=1000003

class Eliminate:
    def __init__(self):
        self.rows={}
    def add(self,v):
        v={k:n%P for k,n in v.items() if n%P}
        while v:
            i=max(v)
            c=v[i]
            if i not in self.rows:
                inv=pow(c,-1,P)
                self.rows[i]={k:t*inv%P for k,t in v.items()}
                return True
            for k,t in self.rows[i].items():
                y=(v.get(k,0)-c*t)%P
                if y:v[k]=y
                else:v.pop(k,None)
        return False

@cache
def profiles(n,a,x,y,low=(0,0)):
    if n==0:return ((),) if not (x or y) else ()
    if x+y<n or x+y>n*a or x<0 or y<0:return ()
    out=[]
    for atom in atoms((x,y),a):
        if atom<low or not any(atom):continue
        i,j=atom
        for v in profiles(n-1,a,x-i,y-j,atom):out.append((atom,)+v)
    return tuple(out)

def check(a,n,c,x,y):
    N=n-2*c
    L=cutoff(N,2)
    J=min(cutoff(N-3,2),n-3)
    assert x<=c*(a-1) and y<=c*(a-1) and J>=0
    basis=profiles(n,a,x,y)
    indices={u:i for i,u in enumerate(basis)}
    e=Eliminate()
    # Use averaged orbit sums. Multiplication by the sum counts the
    # possible occurrences of the changed site on the input side.
    for i,j in ((0,1),(1,0)):
        for mon in profiles(n,a,x-i,y-j):
            row=Counter()
            for t,(b,d) in enumerate(mon):
                if b+d==a:continue
                v=tuple(sorted(mon[:t]+((b+i,d+j),)+mon[t+1:]))
                row[indices[v]]+=1
            e.add(row)
    quotient=len(basis)-len(e.rows)
    # Independently count this weight of the quotient via Section 6.
    # A binary type (x+y-i,i) contains (x,y) once for 0 <= i <= y.
    assert x>=y and (n-1)*a>=2*(x+y)
    def multiplicity(j):
        return sum(ordinary(j,a,tuple(filter(None,(j*a-x-y,x+y-i,i))))
                   for i in range(y+1))
    assert quotient==multiplicity(n)-multiplicity(n-1)
    plain=marked=0
    for v,i in indices.items():
        if any(sum(z)==2 for z in v):continue
        if sum(sum(z)>1 for z in v)>L:continue
        assert e.add({i:1})
        plain+=1
    # For each high-degree multiset choose the unique possible monomial
    # multiplying (u1 v2-u2 v1)^2 in this weight, with v the double.
    high={tuple(z for z in v if sum(z)>2) for v in basis}
    for w in sorted(high):
        if len(w)>J:continue
        b=x-sum(z[0] for z in w)-2
        d=y-sum(z[1] for z in w)-2
        if min(b,d)<0 or len(w)+b+d+3!=n:continue
        vec={}
        for j in range(3):
            v=tuple(sorted(w+((j,2-j),)+((1,0),)*(b+2-j)+((0,1),)*(d+j)))
            vec[indices[v]]=(-1)**j*comb(2,j)
        assert e.add(vec)
        marked+=1
    assert quotient>=plain+marked
    return len(basis),quotient,plain,marked

if __name__=='__main__':
    print('prime',P)
    print('a n c L J weights ambient quotient plain one-double')
    for a,n,c in [(5,9,2),(6,10,2),(8,9,1),(8,10,2),(9,11,2),(10,13,2),(12,14,1)]:
        result=[]
        for t in range(n,n+8):
            for y in range(t//2+1):
                x=t-y
                if x<=c*(a-1):result.append(check(a,n,c,x,y))
        print(a,n,c,cutoff(n-2*c,2),cutoff(n-2*c-3,2),len(result),
              *(sum(col) for col in zip(*result)),flush=True)
        profiles.cache_clear();weight.cache_clear()
