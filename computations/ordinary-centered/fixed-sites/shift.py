"""Check the shifted unit deletion by direct finite multiset counting."""
from collections import Counter
from functools import cache
from fixed import reference
assert __debug__


@cache
def series(n,d,shift,k):
    # One extra letter for a one-row gamma. Omit the multiset unit at shift one.
    f=[Counter() for _ in range(n+1)]
    f[0][0,0,0]=1
    for i in range(d+1):
        for j in range(d+1-i if k==2 else 1):
            for t in range(d+1-i-j):
                if shift and not i+j+t:
                    continue
                for h in range(1,n+1):
                    for (a,b,c),w in f[h-1].items():
                        if b+c+j+t<=9:
                            f[h][a+i-shift,b+j,c+t]+=w
    pol=f[n]
    # Expand factors 1 - x, 1 - y, 1 - y/x and the small Weyl factors.
    for u,v,r in [(1,0,0),(0,0,1),(-1,0,1)]+([(0,1,0),(-1,1,0),(0,-1,1)] if k==2 else []):
        for (a,b,c),w in list(pol.items()):
            pol[a+u,b+v,c+r]-=w
    return pol


def main():
    cnt=Counter()
    example=None
    for n,c,e in ((4,4,1),(5,5,1),(5,5,3),(6,5,2),(6,6,2),(6,7,1)):
        for k in (1,2):
            for B in range(1,n*c//2+1):
                for q in (range(1,min(8,B)+1) if k==2 else [0]):
                    for p in range(1,min(q or B,9-q)+1):
                        tail=(B,q,p) if k==2 else (B,p)
                        if n*c-sum(tail)<B:
                            continue
                        def mult(m,d):
                            return reference((m*d-sum(tail),)+tail,m,d)
                        S,R,T=mult(n,c+e),mult(n,c),mult(n+1,c)
                        G=series(n+1,c,1,k)[B-n-1,q,p]
                        L=series(n,c+e,0,k)[B,q,p]-series(n,c,0,k)[B,q,p]
                        assert G==T-R>=0 and L==S-R and G-L==T-S
                        cnt["steps"]+=1
                        cnt["negative shifted exponent"]+=B<n+1
                        cnt["positive gain at negative exponent"]+=B<n+1 and G>0
                        cnt["shift changes lookup"]+=G!=series(n+1,c,1,k)[B,q,p]
                        cnt["positive outer gain"]+=G>0
                        cnt["positive cap change"]+=L>0
                        cnt["decrease in grouped step"]+=T<S
                        cnt["decrease in ordinary adjacent step"]+=T<S and n==c and e==1
                        if G and T<S and example is None:
                            example=(n,c,e,tail,S,R,T,G,L)
        series.cache_clear()
    for key in sorted(cnt):
        print(key,cnt[key])
    assert cnt["decrease in ordinary adjacent step"]==0
    assert cnt["positive gain at negative exponent"] and cnt["shift changes lookup"]
    print("finite decrease n c e tail S R T G L",example)


if __name__=="__main__":
    main()
