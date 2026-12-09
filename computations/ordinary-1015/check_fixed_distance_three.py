"""Exact ternary-cubic target characters for the one-row excess/deficit example."""
from collections import defaultdict
from itertools import permutations


def weights(n):
    return [(i,j,n-i-j) for i in range(n+1) for j in range(n+1-i)]


def coefficient_terms(c):
    # Keys comprise X-degree, Y-degree, nonvacuum slot count, and U weight.
    states={(0,0,0,0,0,0):1}
    def factor(x,y,slots,weight,exterior):
        new=defaultdict(int)
        for (v,w,l,i,j,k),mult in states.items():
            top=min((c-v)//x if x else c+1, (c-w)//y if y else c+1)
            if exterior:
                top=min(top,1)
            for n in range(top+1):
                key=(v+n*x,w+n*y,l+n*slots,i+n*weight[0],j+n*weight[1],k+n*weight[2])
                new[key]+=(-1 if exterior and n else 1)*mult
        return {key:value for key,value in new.items() if value}
    for s in range(c+1):
        for r in range(min(c,s+3)+1):
            if (r,s)!=(0,0):
                for wt in weights(3+s-r):
                    states=factor(r,s,1,wt,False)
    for j in range(3):
        basis=tuple(int(i==j) for i in range(3))
        states=factor(1,0,0,tuple(-v for v in basis),True)
        states=factor(0,1,0,basis,True)
    states=factor(1,1,0,(0,0,0),True)
    return {(l,i,j,k):v for (x,y,l,i,j,k),v in states.items() if x==y==c}


def vacuum_weights(maximum):
    layers=[defaultdict(int) for _ in range(maximum+1)]
    layers[0][0,0]=1
    for i,j,k in weights(3):
        for degree in range(1,maximum+1):
            for (u,v),mult in layers[degree-1].items():
                layers[degree][u+i,v+j]+=mult
    return layers


def multiplicity(m,terms,vacuum):
    result=0
    for p in permutations((2,1,0)):
        sign=(-1)**sum(x<y for h,x in enumerate(p) for y in p[h+1:])
        highest=(m+2-p[0],m+1-p[1],m-p[2])
        for (slots,i,j,k),value in terms.items():
            if slots<=m and highest[2]>=k:
                result+=sign*value*vacuum[m-slots].get((highest[0]-i,highest[1]-j),0)
    return result


if __name__=='__main__':
    maximum=48
    vacuum=vacuum_weights(maximum)
    expansions=[coefficient_terms(c) for c in (0,1,2)]
    print('m   source,target at c=0,1,2 with rho=delta=(c)')
    for m in range(6,maximum+1,2):
        target=[multiplicity(m,terms,vacuum) for terms in expansions]
        assert target[0]==sum(1 for j in range(m//6+1) if (m-6*j)%4==0)
        assert all(s<=t for s,t in zip((1,0,1),target))
        print(m,*zip((1,0,1),target),flush=True)
