"""Independent rank tests for pair-collision conditions with any tail dimension."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import comb,prod
from functools import lru_cache
from check_fable65 import compositions
P=1009
@lru_cache(None)
def pair(x,y):
    n=tuple(i+j for i,j in zip(x,y))
    # F(A+B,A-B) for a product of two monomials, restricting to low orders.
    def pol(i,j):
        return tuple(sum((-1)**(k-l)*comb(i,l)*comb(j,k-l)
                      for l in range(max(0,k-j),min(i,k)+1)) for k in range(i+j+1))
    pieces=[pol(i,j) for i,j in zip(x,y)]
    data={}
    for u in product(*(range(i+1) for i in n)):
        if sum(u[:2])>=sum(u[2:]):continue
        c=prod(p[k] for p,k in zip(pieces,u))
        if c:data[(n,u)]=c
    return data
def column(w):
    out=Counter()
    # Coefficient of each fixed ordered residual word in an orbit sum.
    for x in set(w):
        z=list(w); z.remove(x)
        for y in set(z):
            r=z.copy(); r.remove(y)
            for t,c in pair(x,y).items():out[(tuple(r),t)]+=c
    return out
def check(a,b,d,limit):
    pivots=[{} for _ in range(limit+1)]
    dims=Counter()
    for w in combinations_with_replacement(list(compositions(a,d+2)),b):
        s=sum(sum(x[2:]) for x in w)
        if s>limit:continue
        dims[s]+=1
        m=pivots[s]; c={k:v%P for k,v in column(w).items() if v%P}
        while c:
            k=min(c)
            if k not in m:
                u=pow(c[k],-1,P)
                m[k]={j:u*v%P for j,v in c.items()}
                break
            u=c[k]
            for j,v in m[k].items():
                t=(c.get(j,0)-u*v)%P
                if t:c[j]=t
                else:c.pop(j,None)
    for s in range(limit+1):
        expected=comb(b+a-s,b)*comb(b*d+s-1,s) if s<=a else 0
        assert dims[s]-len(pivots[s])==expected,(a,b,d,s,dims[s],len(pivots[s]),expected)
        print(a,b,d,s,dims[s],len(pivots[s]),expected)
if __name__=='__main__':
    print('a b tail-dimension degree target-dim obstruction-rank kernel-dim')
    for p in [(2,3,1,5),(3,4,1,6),(4,5,1,6),(2,3,2,4),(3,4,2,4),(2,3,3,3)]:
        check(*p)
