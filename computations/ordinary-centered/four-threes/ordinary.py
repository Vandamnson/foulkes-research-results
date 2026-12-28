"""Extract ordinary plethysms, compare two cutoffs and check the corrections."""
from early import *
import window
import involution

def rows(M):
    return ((3,M-1,M,1-M),(4,M-2,M+1,-M-1),
            (3,M-3,M+3,-M-9),(4,M-3,M+3,-M-13))

def marked(n,c,row):
    g,t,m,beta=row
    return combine((prod(G(c,n-m-j),E(c-g+1,j),B(m*c+beta-g*j+1)),(-1)**(j-t))
                   for j in range(t,min(n-m,c+1-g)+1))

def image(M,J,c):
    L=M*c-M+1-J
    w=c-J
    if w<0:return ()
    return combine(((mul(B(L+1),G(J,w)),1),
                    (mul(B(L-2*J+1),G(J,w-2)),-1),
                    (mul(B(L+w-2*J+3),G(J-1,w-2)),-1)))

def split(M,J,c):
    L=M*c-M+1-J
    w=c-J
    ans=mul(B(L+3*w+1),G(J-3,w))
    for a in (2,0,-2):
        ans=add(ans,mul(B(L+2*w-J+a+1),G(J-2,w-1)))
    return add(ans,mul(B(L+w-2*J+1),G(J-1,w-2)))

def charge(M,J,c):
    return add(mul(B((M+3)*c-M-3*J+1),E(c-2,J-3)),
               mul(B((M+3)*c-M-4*J),E(c-3,J-3)))

def relations(M,J,h):
    if J>M-2 or not 0<=h<=J+1:return ()
    r=M-2
    z=()
    for m,b,alpha in ((M,J+1,J*(J+1)-2*r-1),(M+1,J,J*J-2*r-6)):
        length=max(0,alpha) if h==J+1 else alpha-(J+1-h)*b
        z=add(z,prod(B(length),E(m,h)))
    return mul(B((-1)**(J+1-h)),z)

def test(r,stop):
    M=r+2
    nu=(4,)+(3,)*(r-1)
    p=sum(nu)
    maxsize=stop+4
    involution.BITS=comb(comb(maxsize+r+1,maxsize)+maxsize,maxsize).bit_length()+8
    involution.B=1<<involution.BITS

    @cache
    def K(n,c):
        if n<M or n*c<p+8 or c<2:return ()
        return involution.direct(n,c,nu)

    def full(n,c):
        t=Counter()
        for tau,i in involution.strips(nu):
            for xi,j in involution.strips(tau):
                for l,w in enumerate(involution.partial(n,c,xi)):
                    t[l-j]+=(-1)**(i+j)*w
        lo=min([l for l,w in t.items() if w]+[0])
        v=tuple(t[i] for i in range(lo,n*c-p-lo+1))
        assert v==v[::-1]
        return v

    @cache
    def inv(s,c):
        return combine((prod(E(c+1,i),K(s-i,c)),(-1)**i)
                        for i in range(min(c+1,s-M)+1))

    @cache
    def euler(s,c):
        J=s-M
        a=mul(B(M*c-M+2-J),G(J,c-J))
        b=mul(B((M+1)*c-M-J-1),G(J-1,c-J+1))
        return add(inv(s,c),add(a,b,-1),(-1)**((r-J)%2))

    @cache
    def P(s,c):
        J=s-M
        if s>p:return ()
        if J<=r:return inv(s,c)
        if J==r+1:
            q=charge(M,J,c)
            b=mul(B((M+1)*c-M-J-1),G(J-1,c-J+1))
            same(add(b,image(M,J,c),-1),q,r,J,c)
            if c>=s:same(image(M,J,c),split(M,J,c),r,J,c)
            return add(euler(s,c),q,-1)
        return euler(s,c)

    def num(f,s,g):
        return combine((prod(E(s+1,i),f(s,g-i)),(-1)**i)
                       for i in range(min(s+1,g-2)+1))

    pairs=rank=0
    for s in range(M,stop+1):
        J=s-M
        for c in range(2,stop+3):
            check(P(s,c))
            if c==2:assert not any(P(s,c))
            if c>=3:
                pos=add(B(s*c+2-M),B(s*c-M-2) if s>M else ())
                same(full(s,c),add(K(s,c),pos,(-1)**r),s,c)
                if J<=r:same(K(s,c),window.K(s,c,J),s,c)
        for g in range(2,s+3):
            h=s-g
            if J<=1:
                v=num(P,s,g)
                if J==0:same(v,B(r) if h==-1 else (),s,g)
                else:same(v,first(r).get(h,()),s,g)
                continue
            f=num(P if J<=r else euler,s,g)
            if J==2 and h<=1:f=add(f,second(r,h),-1)
            if J>=3:f=add(f,relations(M,J,h),-1)
            check(f)
            if h==1:same(f,last(r,J),r,J,h)
            if h<=0:assert not any(f),(r,J,h)
            if J==r+1 and g==r:check(add(f,B(r*r+r-4),-1))
            if r==2 and J==2 and g==4:assert hw(f)=={9:1,5:2,3:2,1:1}
            rank+=sum(f)
        if s>p:continue
        for y in range(1,5):
            a,b=s,s+y
            for n,c in [(a,b),(b,a)]:
                Y=combine((prod(G(c,n-l),P(l,c)),1) for l in range(M,min(p,n)+1))
                Z=combine((marked(n,c,row),1) for row in rows(M))
                same(K(n,c),add(Y,Z),r,n,c)
            check(add(K(b,a),K(a,b),-1))
            pairs+=1
    assert type(rank)==int
    print("r",r,"through",stop,"remaining numerator rank",rank,"ordinary comparisons",pairs,flush=True)
    for f in (involution.partial,involution.coeff,window.schur,window.plain,window.K,window.packed):
        f.cache_clear()

if __name__=="__main__":
    for r in range(2,7):test(r,min(3*r+2,14))
