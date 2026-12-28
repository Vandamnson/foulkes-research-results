"""Compare the signed layers with an independent Weyl and shear Euler calculation."""
from collections import Counter
from special import *
import cutoff
from full import strips, clean, ordinary
sys.path.insert(0,'../root-contraction')
from involution import direct, partial, coeff
assert __debug__

def total(data):
    z=()
    for sign,x in data:z=add(z,x,sign)
    return clean(z)
def diff(A,B):return clean(add(A,B,-1))
def equal(A,B,*tag):
    w=diff(A,B)
    assert not w,(tag,list(hw(w).items())[:8])
def koszul(i,g,f):
    return total(((-1)**j,mul(wedge(i,j),f(g-j))) for j in range(min(i+1,g-2)+1))
def A(r,J,c):
    return mul(G(J,c-J),b(r*c-r+2-J))
def B(r,J,c):
    return mul(G(J-1,c-J+1),b((r+1)*c-r-J-1))
def rows(r,c):
    l=r*c-2*r+1
    w=c-r
    return [(l+3*w,r-3,w),(l+2*w-r+2,r-2,w-1),(l+2*w-r,r-2,w-1),
            (l+2*w-r-2,r-2,w-1),(l+w-2*r,r-1,w-2)]
def image(r,c):
    return total((1,mul(U(u),G(j,t))) for u,j,t in rows(r,c))
def tails(r,m,c):
    for h,t,M,delta in ((3,r,r,1-r),(4,r-1,r+1,-r-1),(3,r-2,r+3,-r-9),(4,r-2,r+3,-r-13)):
        yield total(((-1)**(j-t),mul(mul(wedge(c-h,j),U(M*c+delta-h*j)),G(c,m-M-j)))
                    for j in range(t,min(m-M,c+1-h)+1))

def trial(r,stats):
    v=r-1
    nu=(3,)*v
    p=sum(nu)
    def k(n,c):
        return clean(direct(n,c,nu)) if n>v+1 else ()
    @cache
    def euler(n,c):
        vals=Counter()
        for tau,i in strips(nu):
            for xi,j in strips(tau):
                for t,w in enumerate(partial(n,c,xi)):
                    vals[t-j]+=(-1)**(i+j)*w
        lo=min([i for i,x in vals.items() if x]+[0])
        y=tuple(vals[i] for i in range(lo,n*c-p+1-lo))
        assert y==y[::-1]
        return clean(y)
    @cache
    def E(n,c):
        return total(((-1)**i,mul(wedge(c,i),euler(n-i,c))) for i in range(min(c+1,n)+1))
    @cache
    def L(n,c):
        return total(((-1)**i,mul(wedge(c,i),k(n-i,c))) for i in range(min(c+1,n-r-1)+1))
    @cache
    def P(n,c):
        if n<r+1 or n>p:return ()
        if n<2*r:return L(n,c)
        if n>2*r:return E(n,c)
        return diff(E(n,c),diff(B(r,r,c),image(r,c)))
    for n in range(r+3,p+1):
        J=n-r
        for c in range(2,n+2):
            if n<2*r and c>=3:
                equal(k(n,c),cutoff.K(n,c,J),"complement",r,n,c)
                stats['complementary minors versus Weyl']+=1
            equal(diff(E(n,c),L(n,c)),total([((-1)**(r-J+1),diff(A(r,J,c),B(r,J,c)))]),
                  "outer",r,n,c)
            stats['two layers including small degrees']+=1
            g=c
            V=koszul(n,g,lambda u:E(n,u))
            if g>r:check(V,r,n,g)
            if g==n-1:equal(V,G(3,v-4) if J==3 else (),r,n,g)
            if g>=n:assert not V
            if r==3:
                equal(V,{2:U(0),3:U(2),4:U(0)}.get(g,()),r,n,g)
            if n>=2*r:continue
            num=koszul(n,g,lambda u:P(n,u))
            alpha=J**2-2*r+2
            beta=alpha-J-4
            if g<=r:check(num,r,n,g)
            if g==r:
                a=add(mul(b(alpha),wedge(r-1,J)),mul(b(beta),wedge(r,J)))
                if (r,J)==(4,3):equal(num,add(U(5),U(1)))
                else:check(diff(num,a),r,J)
                stats['cutoff generators']+=1
            if g>r:
                data=[(1,V)]
                for M,u in ((r,alpha-(g-r)*(J+1)),(r+1,beta-(g-r)*J)):
                    data.append(((-1)**(g-r)*(1 if u>=0 else -1),mul(b(abs(u)),wedge(M-1,n-g))))
                equal(num,total(data),"signed",r,n,g)
                stats['signed numerator equations']+=1
    for c in range(r+1,2*r+5):
        d=B(r,r,c)
        equal(diff(d,image(r,c)),add(mul(U(r*c-r+1+3*c-3*r-1),wedge(c-3,r-3)),
                                         mul(U(r*c-r+1+3*c-4*r-2),wedge(c-4,r-3))),r,c)
        stats['image versus cokernel']+=1
    for a in range(r+3,2*r+3):
        for gap in (1,3):
            c=a+gap
            def reconstruct(n,t):
                return total([(1,mul(G(t,n-j),P(j,t))) for j in range(r+1,min(n,p)+1)]
                         +[(1,z) for z in tails(r,n,t)])
            for m,t in ((a,c),(c,a)):
                equal(reconstruct(m,t),k(m,t),'ordinary',r,m,t)
                if r<=4:equal(k(m,t),ordinary(m,t,nu),'cycles',m,t);stats['cycle traces']+=1
            before=diff(k(c,a),k(a,c))
            check(before,r,a,c)
            stats['ordinary pairs']+=1
            stats['ordinary orders']+=(a*c-p)//2-2
            R=total((sg,mul(G(u,l-j),P(j,u))) for j in (r+1,r+2) for sg,l,u in ((1,c,a),(-1,a,c)))
            equal(R,early(r+1,a,c),r,a,c)
            stats['first two sites']+=1
    for f in (cutoff.packed,cutoff.schur,partial,coeff):f.cache_clear()
    print("through r",r,sorted(stats.items()),flush=True)

if __name__=='__main__':
    stats=Counter()
    for r in range(3,8):trial(r,stats)
