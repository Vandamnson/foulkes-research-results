"""Exact binary Gaussian decompositions with arbitrary third part."""
from check_sixth_fixed import (Counter,defaultdict,one,clean,shift,add,mul,binom,D,
                                divide,partitions,ev,find_intervals)
def raw(x,y,s,S):
    out={}
    for part in partitions(s,s):
        k=len(part)
        V=mul(D(S),*(binom(4,2*(x+y-j)) for j in range(k,S)),
              *(binom(2,2*(y-j)) for j in range(k)))
        for size,count in Counter(part).items():
            for j in range(1,count+1):
                V=divide(mul(V,binom(2,2*(x+j-size))),0,2*j)
        out=add(out,V)
    return out
def base(d,u,S):
    return shift(mul(*(binom(2,-2*j) for j in range(u)),
                     *(binom(2,2*(d-j)) for j in range(S-u))),S,-S-u*(S-u-d))
def slice_poly(S,d):
    def gap(s):return add(raw(0,d,s,S),shift(raw(d,0,s,S),c=-1))
    return add(gap(S),mul(gap(S-1),{(0,0):-1,(0,-2):-1}),shift(gap(S-2),0,-2))
def extract(S,d,h,mode=0):
    P=slice_poly(S,d)
    P0=P
    rows={}
    for i in [*range(h),*range(S,h,-1)]:
        Q=mul(base(d,i,S),D(S))
        a0=i if i<h else S-i-d
        c=find_intervals(P,Q,a0)
        lifted=Counter()
        for j,v in c.items():
            # signed interval of length j+2*a0
            k = (S%2 or 2) if not mode else mode(i,j+2*a0)
            lifted[k,j+(2-k)*a0]+=v
        rows[i]=lifted
        C=add(*({(-k,1-j):v,(k,1+j):-v} for (k,j),v in lifted.items() if k or j))
        P=add(P,shift(mul(divide(Q,0,2),C),c=-1))
    E=shift(P,-S,S+h*(S-h-d))
    for j in range(h):E=divide(E,2,-2*j)
    for j in range(S-h):E=divide(E,2,2*(d-j))
    for j in (S-1,S):E=divide(E,0,2*j)
    assert P==mul(base(d,h,S),E,binom(0,2*S-2),binom(0,2*S))
    return rows,E
def show(S,d,h,mode=0):
    rows,E=extract(S,d,h,mode)
    print('s,d,h',S,d,h,'E',len(E))
    for i,r in rows.items():
        if not r:continue
        x=sorted((j,c) for (k,j),c in r.items())
        print(i,len(r),sum(r.values()),x if len(r)<20 else (x[:6],x[-6:]))
    print([(i,min(v for j,v in E if i==j),max(v for j,v in E if i==j),sum(c for (j,v),c in E.items() if i==j)) for i in sorted(set(x for x,y in E))],flush=True)
if __name__=='__main__':
    import sys
    S,h=map(int,sys.argv[1:3])
    for d in map(int,sys.argv[3:]):show(S,d,h)
