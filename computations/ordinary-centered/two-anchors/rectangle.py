"""Independent ordinary check by Schur involution and two transverse variables."""
from spaces import *
from cluster import mul

@cache
def doubled(n,c,h):
    # Extract u^h v^h minus u^(h+1) v^(h-1) after applying omega.
    # The exterior level i contributes q^binom(i,2) times a Gaussian.
    ans=Counter()
    for h1,h2,sign in ((h,h,1),(h+1,h-1,-1)):
        for k in range(min(h2,n)+1):
            for i in range(min(h1-k,n-k,c)+1):
                for j in range(min(h2-k,n-k-i,c)+1):
                    base=mul(mul(G(c,n-k-i-j),G(c-2,k)),mul(G(c-i,i),G(c-j,j)))
                    shift=(i*(i-1)+j*(j-1))//2
                    x,y=h1-k-i,h2-k-j
                    # Coefficients of 1/((1+u)(1+u/q)) and likewise with v.
                    cross=mul((1,)*(x+1),(1,)*(y+1))
                    for t,f in enumerate(mul(base,cross)):
                        q=t+shift-x-y
                        ans[q]+=sign*(-1)**(x+y)*f
    return {m:ans[m]-ans[m-1] for m in range(2,(n*c-2*h)//2+1)}

def main():
    checks=0
    for n in range(3,9):
        for c in (n,n+1,n+2):
            for h in range(1,min(4,n-2)+1):
                for m,v in doubled(n,c,h).items():
                    assert mult(n,c,m,(2,)*h)==v and v>=0
                    checks+=1
    print('Ordinary cross-checks of the involution',checks)
    print('a m h H S T D L U V')
    strong=0
    for a in range(11,16):
        m=a+1
        for h in range(8,a-1):
            nu=(2,)*h
            mu=(m,)+nu
            S=doubled(a,a+1,h)[m]
            T=doubled(a+1,a,h)[m]
            L=cap(a,m,nu)
            D=centered(a+1,mu)-centered(a,mu)
            U,V=bounds(a,m,nu,1,12)
            assert S==centered(a,mu)>0 and T-S==D-L>=V-U>0
            assert D>=V and U>=L>0
            strong+=1
            if a in (11,15):print(a,m,h,1,S,T,D,L,U,V)
    # Verify Appendix C again with raw two-letter weights and fixed transverse support.
    vals=[]
    for d in range(10,15):
        total=0
        for counts1 in product(range(2),repeat=4):
            i,j,k,l=counts1
            for t in range(d+1):
                # t paired letters at level 1, remaining pairs at level zero.
                if d<i+j+k+l+t:continue
                left=d-j-l
                right=d-i-k
                cost=d-8-k-l-t
                if 0<=cost<=14-d:
                    total+=int((left,right)==(10,10))-int((left,right)==(11,9))
        assert total==counts(14,(2,)*10,d,1,10)[d-8]
        vals.append(total)
    print('Appendix C contributions for d=10 through 14',vals)
    print('Strict certificates with positive source and cap loss',strong)
if __name__=='__main__':main()

