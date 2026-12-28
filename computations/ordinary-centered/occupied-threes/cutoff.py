"""Exact generator multiplicities in the finite range, using complementary minors."""
from functools import cache
from itertools import permutations,combinations
from collections import Counter
import sys
sys.path.insert(0,'../common-roots')
from cluster import G,add,hw,mul,wedge
from full import strips

bits=384
base=1<<bits

def series(x,k,n):
    y=0
    while n:
        if n%2:y=x+(y<<(k*bits))
        n//=2
        if n:
            x+=x<<(k*bits)
            k*=2
    return y

@cache
def changes(mu):
    t=Counter()
    for l in range(1,len(mu)+1):
        for I in combinations(range(len(mu)),l):
            for k in range(1,mu[I[-1]]+1):
                a=list(mu)
                for j in I:a[j]-=k
                t[l,k,tuple(sorted(filter(None,a),reverse=True))]+=l*(-1)**((l+1)*(k-1))
    return tuple(t.items())

@cache
def packed(n,c,mu):
    if n>c-2+sum(mu) or sum(mu)>3*n:return 0
    if not mu:return sum(x<<((i+n*(n-1)//2)*bits) for i,x in enumerate(wedge(c-3,n)))
    v=sum(w*series(packed(n-k,c,a),k,c+l-2)
          for (l,k,a),w in changes(mu) if k<=n)
    value,res=divmod(v,sum(mu))
    assert res==0 and value>=0
    return value

@cache
def schur(n,c,xi):
    tau=tuple(sum(k>=j for k in xi) for j in (1,2,3))
    V=0
    for perm in permutations(range(3)):
        mu=tuple(k-i+p for i,(k,p) in enumerate(zip(tau,perm)))
        if min(mu)<0:continue
        sign=(-1)**sum(i>j for i,j in combinations(perm,2))
        V+=sign*packed(n,c,tuple(sorted(filter(None,mu),reverse=True)))
    return V

@cache
def K(n,c,j):
    if j<1 or c<3 or n>c-2+3*(j-1):return ()
    nu=(3,)*(j-1)
    v=0
    for tau,i in strips(nu):
        for xi,l in strips(tau):v+=(-1)**(i+l)*(schur(n,c,xi)<<(bits*l))
    assert v>=0 and (8*(c+1))**n*2**(2*(j-1)) < base
    m=n*(c-3)+sum(nu)
    out=[]
    for i in range(m+1):
        v,x=divmod(v,base)
        out.append(x)
    assert v==0 and out==out[::-1] and min(hw(out).values(),default=0)>=0,(n,c,j,out[:4],v.bit_length(),out[-4:])
    return tuple(out)

def generators(n,r,J):
    V=()
    for i in range(r-2):
        c=r-i
        P=()
        for j in range(J):
            p=mul(wedge(c,j),K(n-j,c,J-j))
            P=add(P,p,(-1)**j)
        V=add(V,mul(wedge(n,i),P),(-1)**i)
    return V

def main():
    for J in range(3,9):
        for a in range(1,J+4):
            if (J-a)%2:continue
            r=(J*J+2-a)//2
            if r<=J:continue
            gen=generators(r+J,r,J)
            req=mul((1,)*a,G(J,r-J))
            delta=hw(add(gen,req,-1))
            bad=[(i,v) for i,v in delta.items() if v<0]
            print("J",J,"r",r,"a",a,"generator dimension",sum(gen),
                  "required",sum(req),"deficits",bad,flush=True)
            if (J,r)==(3,4):
                assert bad==[(3,-1)] and hw(gen)=={5:1,1:1}
            else:
                assert not bad
        packed.cache_clear()
        schur.cache_clear()

if __name__=='__main__':main()
