"""Cross-check the second transvectants and the marked partition comparisons."""
from collections import Counter
import sys
sys.path.insert(0,"../three-rectangle")
import identities
from correction import section
from boundary import test,kernel,cokernel,positive,PRIME
from character import add,clean

def rows(r):
    M=r+2
    return ((3,r+1,M,1-M),(4,r,M+1,-M-1),(3,r-1,M+3,-M-9),(4,r-1,M+3,-M-13))

def two_rows():
    count=rank=0
    for r in range(2,6):
        M=r+2
        for c in range(M,10):
            v=[test(M,c,j) for j in range(M-1,c+2)]
            rank+=sum(v)
            count+=len(v)
        for c in range(3,24):
            for j in range(M-1,c+2):
                assert positive(kernel(M,c,j)) and positive(cokernel(M,c,j))
    print("transvectants",count,"sum of ranks",rank,"prime",PRIME)

def check_pairs():
    stats=Counter()
    for z in range(3):
        r=2+z
        for i,(g,t,m,b) in enumerate(rows(r)):
            k=m-g+1
            c=m*m+2*t*k-t+b+1-(t+1)*k
            assert c-(t-1+k+g)==(8,14,28,24)[i]+(8,9,15,14)[i]*z+2*z*z
            assert c+(m-1)*(r+2-m-t)==(6,9,12,8)[i]+(4,4,7,6)[i]*z+z*z
            assert c-(t-1)**2==(11,20,36,32)[i]+(6,9,17,16)[i]*z+z*z
    for r in range(2,9):
        for a in range(r+2,2*r+9):
            for b in range(a+1,a+6):
                for row in rows(r):
                    if row[1]==1:continue
                    original=clean(add(section(b,a,*row),section(a,b,*row),-1))
                    identities.check(a,b,row,original,stats)
    for k,v in sorted(stats.items()):print(k,v)

if __name__=="__main__":
    two_rows()
    check_pairs()
