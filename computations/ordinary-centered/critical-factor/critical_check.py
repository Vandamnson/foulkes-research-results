"""Expand equations on linear multiples directly, without slot branching."""
from functools import lru_cache
from itertools import product

P = 1009


@lru_cache(None)
def powers(d,n):
    if n==1:
        return ((d,),)
    return tuple((a,)+r for a in range(d+1) for r in powers(d-a,n-1))


def monomials(m,d,weight,first=0):
    mon=powers(d,len(weight))
    if m==1:
        if weight>=mon[first]:
            yield (weight,)
        return
    for i in range(first,len(mon)):
        rem=tuple(u-v for u,v in zip(weight,mon[i]))
        if min(rem)>=0:
            for tail in monomials(m-1,d,rem,i):
                yield (mon[i],)+tail


def factor(m):
    # Coefficient of x^m in (sum u_i x_i) * (sum v_q x^q).
    return [(i,m[:i]+(a-1,)+m[i+1:]) for i,a in enumerate(m) if a]


def column(equation):
    # The u-exponents are determined by total weight minus total v-weight.
    data={}
    for choice in product(*(factor(row) for row in equation)):
        key=tuple(sorted(q for _,q in choice))
        data[key]=(data.get(key,0)+1)%P
    return {k:c for k,c in data.items() if c}


def test(d,wt,nullity):
    assert sum(wt)==d*(d+1)
    pivots={}
    count=0
    for mon in monomials(d+1,d,wt):
        count+=1
        col=column(mon)
        while col:
            i=min(col)
            if i not in pivots:
                v=pow(col[i],-1,P)
                pivots[i]={k:c*v%P for k,c in col.items()}
                break
            u=col[i]
            for k,c in pivots[i].items():
                a=(col.get(k,0)-c*u)%P
                if a:
                    col[k]=a
                else:
                    col.pop(k,None)
    print("d",d,"weight",wt,"columns",count,"rank",len(pivots),
          "nullity",count-len(pivots),flush=True)
    assert count-len(pivots)==nullity


if __name__=="__main__":
    for d in range(1,4):
        test(d,(d,)*(d+1),int(d%2==0))
    test(4,(8,5,4,3),0)
    test(5,(14,10,6),0)
    test(6,(26,11,5),0)
