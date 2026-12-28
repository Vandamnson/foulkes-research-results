"""Finite short-index products, including the neighbouring term that pays a loss."""
from spectrum import binomials, difference, G, mul
from collections import Counter

def multiplicity(g,z,e):
    # g is a weight list and z consists of coefficients of U_(2j).
    m=len(g)-1
    if (m-e)%2:return 0
    def w(i):return g[(m-i)//2] if i<=m else 0
    return sum(c*(w(abs(e-2*j))-w(e+2*j+2))
               for j,c in enumerate(z) if c and 2*j<=m+e)

def tests(x):
    L=2*x+1
    B=list(binomials(L))
    for j in range(1,x+1):
        z=difference(B[j],B[j-1])
        if min(z)>=0:continue
        indices=(range(x) if j==1 else
                 sorted({0,2,4}|{2*r for r,c in enumerate(z) if c<0}))
        i=x+1-j
        for n in range(2,5):
            if n+i<5:continue
            for k in range(n-1):
                t=i+k
                P=L+t
                g=mul(G(n,P),G(i,k))
                bad=[(e,m) for e in indices if (m:=multiplicity(g,z,e))<0]
                if not bad:continue
                assert bad==[(0,-1)]
                if t==1:
                    assert x in (1,2) and n==4
                else:
                    assert i==t and t>=2
                    # i-1 at the same s,t,x. Its coefficient at zero is positive.
                    z2=difference(B[j+1],B[j])
                    g2=mul(G(n+1,P),G(i-1,k+1))
                    assert multiplicity(g2,z2,0)>=1
                yield x,t,j,n
    G.cache_clear()

def main():
    losses=[b for x in range(1,129) for b in tests(x)]
    singles=[(x,n) for x,t,j,n in losses if t==1]
    assert singles==[(1,4),(2,4)]
    rest=Counter((j,n) for x,t,j,n in losses if t>=2)
    print("twist one, (x,n) with a loss at zero",singles)
    print("larger twists, (j,n) with a loss at zero and a positive partner",
          sorted(rest.items()))
    print("s>=5, 1<=j<=x, 1<=x<=128, 2<=n<=4")
    b=list(binomials(5))
    for n in (4,6,8):
        g=G(n,6)
        z=difference(b[2],b[1])
        v=multiplicity(g,z,2)
        assert v>=1
        print("weight two multiplicity at x=2,t=1,s=",n+1,"is",v)

if __name__=="__main__":main()
