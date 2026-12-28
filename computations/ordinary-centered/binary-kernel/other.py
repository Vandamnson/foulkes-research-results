"""Auxiliary adjacent terms at length through 257."""
import sys
sys.path.insert(0,"../adjacent-twists")
from spectrum import binomials, difference, G, mul
from short import multiplicity


def finite():
    hist={}
    for x in range(1,129):
        L=2*x+1
        B=list(binomials(L))
        for j in range(1,x+1):
            z=difference(B[j],B[j-1])
            if min(z)>=0:continue
            indices=(range(x) if j==1 else
                     sorted({0,2,4,6}|{2*r for r,c in enumerate(z) if c<0}))
            i=x-j
            for n in range(4,39):
                for k in range(max(2,4-i),n-1):
                    P=L+i+k+1
                    if n>4 and P>38:break
                    if min(n,P)>8:continue
                    g=G(n,P)
                    bad=[(e,m) for e in indices if (m:=multiplicity(g,z,e))<0]
                    if bad:
                        all_factors=mul(mul(g,G(i,k)),(1,)*(k-1))
                        assert all(multiplicity(all_factors,z,e)>=0 for e in indices)
                        print("used remaining factors at",x,j,i,n,k,P)
                    hist[n==4]=hist.get(n==4,0)+1
        G.cache_clear()
    print("products at index four",hist[True],"larger bounded indices",hist[False])


if __name__=="__main__":
    finite()
