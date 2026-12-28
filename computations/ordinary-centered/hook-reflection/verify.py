"""Independent Gaussian products, shift bookkeeping and ordinary comparisons."""
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, "../odd-exterior")
from gaussian import G, mul, diff, test
from residual import C, U, add, trim

def marginal(t,u,v):
    A=u+v
    N=t+A
    S=diff(G(u,v-2), G(v,u-2))
    P=mul(G(t,A),S)
    B=mul(G(u+t+1,v-1),G(u,t))
    J=diff(mul(U(N),P),B)
    test(J)
    assert len(J)==u*v+t*A+t+v-u
    return J

def samples():
    count=0
    for line in Path("finite.txt").read_text().splitlines():
        if not line.startswith("sample "):continue
        N,t,u,digest=map(int,line.split()[1:])
        J=marginal(t,u,N-t-u)
        out=0
        for j in range((len(J)-1)%2,N,2):
            i=(len(J)-1-j)//2
            assert J[i]>J[i-1]
            out=(257*out+J[i]-J[i-1])%2**64
        assert out==digest, (N,t,u)
        count+=1
        G.cache_clear()
    assert count==21
    print("finite samples by independent Gaussian products",count)

def shifts(t,u,v):
    # Keep a multiset of exponents for each unshifted positive block.
    N=t+u+v
    d=v-u
    H=t+u+1
    k=v-H
    sigma=(0 if k>=0 else t) if t%2==0 else (1 if k>0 else 4-t)
    low=(t+sigma)//2
    high=t-low
    assert min(low,high)>=0 and 1 not in (low,high)
    def interval(n):return list(range(1-n,n,2))
    def moved(S,x):return [y+x for y in S]
    S=moved(interval(d),sigma)
    assert sorted(moved(interval(low),low-N)+moved(interval(u+v),sigma)
                  +moved(interval(high),N-high))==interval(N)

    def pair(a,b,S,r):
        assert (a-b)%2==0
        if a<=b:
            required=interval(1+b-a)
            shifts=[r]
        else:
            required=[b-a if t%2 else a-b]
            shifts=[r-a if t%2 else r+a]
        assert set(required)<=set(S)
        shifts+=moved(set(S)-set(required),r)
        assert max(map(abs,shifts))<=N

    if t%2==0:
        pair(H,v,S,0)
    else:
        chosen=moved(interval(k+2),1) if k>0 else [k,k+2]
        assert set(chosen)<=set(S)
        assert all(abs(j)<=N for j in set(S)-set(chosen))
        pair(H,v-1,moved(chosen,-1),H)
        pair(H-1,v,moved(chosen,-1),1-v)
    return t%2,(k>0)-(k<0)

def direct():
    branches=Counter()
    for t in range(4,16):
        for u in range(4,13):
            for d in range(3,21,2):
                v=u+d
                J=marginal(t,u,v)
                branches[shifts(t,u,v)]+=1
                a,b=u+t+1,v+t+1
                S=diff(G(u,v-2),G(v,u-2))
                R=add(C(a,b,t+2),mul(U(t),mul(G(t+1,u+v),S)))
                assert trim(R)==trim(add(J,mul(G(b,u-1),G(v,t))))
        G.cache_clear()
    print("full comparisons, by parity of t and sign of k",sorted(branches.items()))
    for t in (4,5,15,16,101,200,1001,1002):
        for u in (4,5,61,602):
            for d in (3,5,7,101,103,401,1201):
                shifts(t,u,u+d)
    for t,u,v in ((4,4,263),(5,7,258),(8,9,254),(9,128,133),
                  (261,4,7),(26,14,231),(87,90,95)):
        marginal(t,u,v)
        G.cache_clear()
    print("large full comparisons",7)

def ordinary():
    sys.path.insert(0,"../two-column-splitting")
    from splitting import character, clean, direct, hw, add, product, string, G
    count=0
    for m,l in ((3,3),(4,3),(4,4),(5,3),(6,4)):
        p=m+l
        for x in (3,4,6):
            for d in (3,5,7):
                a=p+x
                b=a+d
                target,source=character(b,a,m,l),character(a,b,m,l)
                if a==9 and d==3:
                    nu=(2,)*l+(1,)*(m-l)
                    assert target==clean(direct(b,a,nu))
                    assert source==clean(direct(a,b,nu))
                budget=product(string(m-l+1),G(b,x),G(p-2,x+d+1))
                excess=clean(add(add(target,source,-1),budget,-1))
                assert min(hw(excess).values())>0
                count+=1
    print("ordinary strengthened comparisons", count)
    print("source and target by transverse extraction at (9,12) and three twos")

if __name__=="__main__":
    direct()
    ordinary()
    samples()
