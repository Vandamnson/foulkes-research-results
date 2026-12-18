"""Three retained rows. Independently sum vertical strips over the suffix
and compare both resulting count increments with full binary weight tables."""
from itertools import permutations,product
from collections import Counter
from functools import cache
from pathlib import Path
import sys
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'polynomial-height'))
from increments_check import G, H, first, degree_change
from coefficients import weyl_table

@cache
def vertical(shape):
    ans=[]
    for moves in product((0,1),repeat=len(shape)):
        out=tuple(i-j for i,j in zip(shape,moves))
        if tuple(sorted(out,reverse=True))==out:
            ans.append((tuple(i for i in out if i),sum(moves)))
    return ans

@cache
def suffix_terms(nu):
    # Three applications of sum (-1)^j e_j / W_i^j
    c=Counter()
    for u,i in vertical(nu):
        for v,j in vertical(u):
            for w,l in vertical(v):
                for pi in permutations(range(len(w))):
                    b=tuple(t+r-h for h,(t,r) in enumerate(zip(w,pi)))
                    if min(b,default=0)<0: continue
                    a=tuple(sorted((z for z in b if z),reverse=True))
                    inv=sum(t>s for h,t in enumerate(pi) for s in pi[h+1:])
                    c[j,l,a]+=(-1)**(i+j+l+inv)
    return {x:y for x,y in c.items() if y}

@cache
def weights(n,f,m,shape):
    # m is the exponent of U. The remaining nonpure exponents
    # (retained X and the suffix) are symmetric in the site products.
    out=[[0,0,0] for j in range(n+2)]
    for j in range(n+1):
        for r in range(min(m,j*f)+1):
            g=G(f,n-j,m-r)
            h=H(f,j,r,shape)
            out[j][0]+=g*h
            out[j][1]+=first(f,n-j,m-r)*h
        for r in range(min(m,j*(f+1))+1):
            out[j][2]+=G(f,n-j,m-r)*degree_change(f,j,r,shape)
    out[-1][1]=H(f,n+1,m,shape)
    return out

def conditional(n,f,m,k,nu):
    col=[[0]*3 for _ in range(n+2)]
    for (j,l,b),sign in suffix_terms(nu).items():
        # F=(1-U)(1-X)(1-X/U)
        for i,t,v in product((0,1),repeat=3):
            u=m+j-i+v
            x=k+l-t-v
            if min(u,x)<0:continue
            s=sign*(-1)**(i+t+v)
            shape=tuple(sorted((z for z in (x,)+b if z),reverse=True))
            for row,term in zip(col,weights(n,f,u,shape)):
                for h in range(3):row[h]+=s*term[h]
    return tuple(map(sum,zip(*col))),sum(val<0 for row in col for val in row)

@cache
def direct(n,f,shape):
    (_,tab),=weyl_table(n,f,[shape])
    return tuple(tab)

def at(n,f,m,shape):
    tab=direct(n,f,shape)
    h=m+sum(shape)
    return tab[h]-tab[h-1]

if __name__=='__main__':
    count=bad=tied=0
    for n,k,nu in [(7,2,(2,1)),(8,3,(2,1,1)),(9,3,(2,2,1)),
                   (9,4,(1,1,1,1)),(10,3,(3,2,1))]:
        shape=(k,)+nu
        end=(n*n-sum(shape))//2
        for m in sorted({k,n+1,end-1,end}):
            assert n*n-m-sum(shape)>=m>=k>=nu[0]
            triple,t=conditional(n,n,m,k,nu)
            init=at(n,n,m,shape)
            site=at(n+1,n,m,shape)-init
            cap=at(n,n+1,m,shape)-init
            assert triple==(init,site,cap),(n,m,k,nu,triple,(init,site,cap))
            assert init>=0 and site>=cap>=0
            count+=1
            bad+=t
            tied+=int(n*n-m-sum(shape)==m or m==k or k==nu[0])
            print('n=f',n,'m',m,'k',k,'suffix',nu,'base,site,degree',triple)
        H.cache_clear()
        degree_change.cache_clear()
        weights.cache_clear()
    print(count,'triples agree,',tied,'with a tie at a retained row,',
          bad,'negative signed count summands')

