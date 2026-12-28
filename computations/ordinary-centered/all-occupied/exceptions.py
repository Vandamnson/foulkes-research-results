"""Pascal matching at fixed parameters and the few shorter products."""
from collections import Counter
from ranges import residuals
import sys
sys.path.insert(0,"../odd-exterior")
from gaussian import G,mul,diff,test

def weights(w):
    return Counter({2*i+1-len(w):v for i,v in enumerate(w)})

def triple(a):
    r,B,h,i,d,k,n,S=a
    assert h==r-1
    return (mul(G(d,n-d),(1,)*k),
            mul(G(d-1,n-d+1),(1,)*(k+B)),
            mul(G(d+1,n-d-1),(1,)*max(0,B-k)))

def remainder(a):
    r,B,h,i,d,k,n,S=a
    A,T,C=triple(a)
    E=G(i,n)
    left=weights(mul(E,A))
    right=weights(mul(E,T))
    extra=weights(mul(E,C))
    assert 2*right[2]>=right[0]
    out=Counter({j:2*v for j,v in left.items()})
    for j,v in extra.items():
        out[j+S]+=v
        out[j-S]+=v
    for j,v in right.items():
        if j>0:out[j-S]-=2*v
        if j<0:out[j+S]-=2*v
        if j==0:
            out[-S]-=v
            out[S]-=v
    assert all(v>=0 and out[-j]==v and (j-max(out))%2==0 for j,v in out.items())
    return out

def sufficient(out,N):
    # Subtract complete strings starting with the highest weights above N.
    high=N+1+(N+1-max(out))%2
    return (all(out[j]>=out[j+2] for j in range(high,max(out)+1,2))
            and all(out[j]>=out[high] for j in range(high%2,high,2)))

def combined(a,D):
    r,B,h,i,d,k,n,S=a
    P=D+h
    A,T,C=triple(a)
    pos=mul(A,G(S,P))
    top=mul(C,G(S,P+1))
    if top:
        off=(len(top)-len(pos))//2
        assert off>=0 and 2*off==len(top)-len(pos)
        result=list(top)
        for j,c in enumerate(pos):result[off+j]+=c
        pos=result
    sign=diff(pos,mul(T,G(S,P-1)))
    assert min(sign)>=0
    return mul(sign,G(i,n))

def run():
    limits=Counter()
    grids=Counter()
    for a in residuals():
        r,B,h,i,d,k,n,S=a
        out=remainder(a)
        assert sufficient(out,S+40)
        p0=next(p for p in range(h+3,41) if sufficient(out,S+p))
        limits[p0]+=1
        for D in range(3,p0-h,2):
            if S+i+D<54 and D<=11:continue
            Q=combined(a,D)
            grids['products']+=1
            for x in range(1,D//2+1):
                y=D-x
                if y<i:continue
                Z=diff(G(x+i,y-i),G(y+i,x-i))
                assert min(Z)>=0
                test(mul(Q,Z))
                grids['comparisons']+=1
        G.cache_clear()
    print("sufficient P by count",sorted(limits.items()))
    print("finite supplement",sorted(grids.items()))

if __name__=="__main__":run()
