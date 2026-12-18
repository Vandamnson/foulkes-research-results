"""Exploratory binary transfer from U_n times Sym^k U_(n+1)."""
from collections import defaultdict, Counter
from itertools import combinations_with_replacement, product


def matrix(n,k,power=1):
    blocks=defaultdict(list)
    for v in combinations_with_replacement(range(n+2),k):
        for i in combinations_with_replacement(range(n+1),power):
            col=Counter()
            for j,nu in enumerate(v):
                seed=[((),nu,1)]
                for b,h in enumerate(v):
                    if b==j: continue
                    seed=[(key+(h-e,),w+e,scale*mult)
                          for key,w,scale in seed
                          for e,mult in [(0,n+1-h),(1,h)] if mult]
                for key,w,scale in seed:
                    col[tuple(sorted(key+i)),w]+=scale
            blocks[sum(i)+sum(v)].append(col)
    return blocks


def rank(columns,p=1000003):
    piv={}
    for inp in columns:
        col={k:v%p for k,v in inp.items() if v%p}
        while col:
            x=max(col)
            if x not in piv:
                inv=pow(col[x],-1,p)
                piv[x]={k:(inv*v)%p for k,v in col.items()}
                break
            f=col[x]
            for k,v in piv[x].items():
                t=(col.get(k,0)-f*v)%p
                if t:col[k]=t
                else:col.pop(k,None)
    return len(piv)


if __name__=='__main__':
    for n in range(1,9):
        for k in range(1,9):
            if n*k>26:continue
            blocks=matrix(n,k)
            # Binary equivariance implies a nonzero kernel meets the central weight.
            cols=blocks[(n+k*(n+1))//2]
            print(n,k,len(cols),len(cols)-rank(cols))

