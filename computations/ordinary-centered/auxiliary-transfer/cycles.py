"""Second computation of the four large multiplicities by cycle sums."""
from functools import cache
from itertools import product
from pathlib import Path

def evaluate(n,f,b,s):
    c=6
    d=f-c
    width=c*s

    @cache
    def occupied(m,u,v):
        # m symmetric sites with positive deficit. Record the binary weight.
        if not m:
            return [int(u==v==0)]
        if u<0 or v<0 or u+v<m:
            return []
        ans=[0]*(d*m+u+v+1)
        for k in range(1,m+1):
            for i,j in product(range(1+u//k),range(1+v//k)):
                if i+j==0:
                    continue
                rest=occupied(m-k,u-k*i,v-k*j)
                if not rest:
                    continue
                # Add the binary polynomial of a k-cycle using a sliding sum.
                end=k*(d+i+j+1)
                for residue in range(min(k,len(rest))):
                    value=0
                    for h in range(residue,len(rest)+end-k,k):
                        if h<len(rest):
                            value+=rest[h]
                        if h>=end:
                            value-=rest[h-end]
                        ans[h]+=value
        assert all(x%m==0 for x in ans)
        return [x//m for x in ans]

    # Binary polynomials for the remaining sites, one for each occupancy.
    # Update by permitting exponent i in addition to 0,...,i-1.
    # Coefficients through b suffice. Use the conjugate rectangle to keep
    # just the last width+1 answers with a single array of polynomials.
    coeff=[[1]+[0]*b for j in range(d+1)]
    out=0
    for i in range(1,n+1):
        for j in range(1,d+1):
            line=coeff[j]
            old=coeff[j-1]
            for h in range(min(b,j*i),i-1,-1):
                line[h]+=old[h-i]
        m=n-i
        if m>width:
            continue
        empty=coeff[d]
        # One factor (1-y)(1-qy) per deficit letter.
        choices=[(0,0,1),(1,0,-1),(1,1,-1),(2,1,1)]
        for x in product(choices,repeat=s):
            sign=x[0][2]*(x[1][2] if s==2 else 1)
            index=b-sum(t[1] for t in x)
            for perm in range(s):
                u=c-x[0][0]+perm
                v=c-x[1][0]-perm if s==2 else 0
                poly=occupied(m,u,v)
                for j,t in enumerate(poly[:index+1]):
                    h=index-j
                    out+=(-1)**perm*sign*t*(empty[h]-(empty[h-1] if h else 0))
    occupied.cache_clear()
    return out

def main():
    records=(Path(__file__).resolve().parent/"example.txt").read_text().splitlines()
    for row in (2,6):
        a,b,x,y,c,r=map(int,records[row].split()[-6:])
        assert (a,b,c,r) in ((72,73,6,69),(128,129,6,125))
        assert x+y+c*r==a*b
        for s,(n,f) in enumerate(((a,b),(b,a)),1):
            result=evaluate(n,f,y-c,s)
            print(n,f,result,flush=True)
            assert result==int(records[row+s].split()[1])
    print("All checks passed.")
if __name__=="__main__":
    main()
