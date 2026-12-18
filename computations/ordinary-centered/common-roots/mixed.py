"""Two computations with additions and deletions. Only used for small profiles."""
from functools import cache
from itertools import product
from math import comb
from collections import Counter
from weights import times_geometric, small_char, alternant, BASE
from cluster import G, add, mul, hw, wedge
from full import ordinary, clean, strips, includes


def shape(v):
    return tuple(sorted((x for x in v if x),reverse=True))


@cache
def changes(T,k):
    out=Counter()
    for a in product(*(range(t//k+1) for t in T)):
        out[sum(a),shape(x-k*y for x,y in zip(T,a))]+=1
    return out


@cache
def subtract(T,k):
    out=Counter()
    for i,t in enumerate(T):
        if t>=k:
            out[shape(T[:i]+(t-k,)+T[i+1:])]+=1
    return out


@cache
def weight(n,l,A,B):
    # Symmetric sites in R times positive and dual letters modulo their
    # contractions. The binary letters in R are independent here.
    if not A and not B:return small_char(l,n)
    v=0
    for k in range(1,max(A+B)+1):
        if k<=n:
            for (i,C),g in changes(A,k).items():
                for (j,D),h in changes(B,k).items():
                    if i+j and l+j>=i:
                        x=weight(n-k,l,C,D)
                        v+=(i+j)*g*h*times_geometric(x,k,l+j-i+1)
        for C,g in subtract(A,k).items():
            for D,h in subtract(B,k).items():
                v-=2*g*h*weight(n,l,C,D)
    v,rem=divmod(v,sum(A)+sum(B))
    assert not rem
    return v


@cache
def alternate_weight(n,l,T):
    # Exterior site cycle index after changing the reference width by one.
    if not T:
        w=l-n+1
        return small_char(w,n)*BASE**(n*(n-1)//2) if w>=0 else 0
    v=0
    for k in range(1,min(T[0],n)+1):
        for (j,rem),mult in changes(T,k).items():
            if j:
                v+=(-1)**(k-1)*j*mult*times_geometric(alternate_weight(n-k,l,rem),k,l+j+1)
    v,err=divmod(v,sum(T))
    assert not err
    return v


@cache
def branch(n,l,alpha,beta):
    assert len(alpha)+len(beta)<=n
    if alpha and alpha[0]==1 and 2*len(alpha)>=n and l>0:
        comp=tuple(x+1 for x in beta)+(1,)*(n-len(alpha)-len(beta))
        raw=sum(h*alternate_weight(n,l-1,B) for B,h in alternant(comp).items())
    else:
        raw=sum(g*h*weight(n,l,A,B) for A,g in alternant(alpha).items()
                for B,h in alternant(beta).items())
    assert raw>=0
    assert (l+sum(beta)+1)**n*prod_counts(n,alpha+beta)<BASE
    poly=[]
    for _ in range(n*l+sum(beta)-sum(alpha)+1):
        raw,c=divmod(raw,BASE)
        poly.append(c)
    assert raw==0 and poly==poly[::-1] and all(m>0 for m in hw(poly).values())
    return tuple(poly)


def prod_counts(n,T):
    out=1
    for t in T:out*=comb(n+t-1,t)
    return out


def direct(n,c,r,tau,beta):
    # Add the binary-dual incidence Euler factors and the positive
    # binary/transverse Weyl factors. The binary exponent loses each
    # second-letter removal on the positive side and gains it on the dual.
    l=c-r
    D=n*l-sum(tau)+sum(beta)
    alt=Counter()
    for a,i in strips(tau):
        for A,j in strips(a):
            for b,u in strips(beta):
                for B,v in strips(b):
                    sg=(-1)**(i+j+u+v)
                    for t,num in enumerate(branch(n,l,A,B)):
                        alt[t+v-j]+=sg*num
    out=[0]*(D+1)
    for t in range(max(tau,default=0),D//2+1):
        m=alt[t]-alt[t-1]
        assert m>=0
        for h in range(t,D-t+1):out[h]+=m
    return tuple(out)


def grass(n,c,r,tau,beta):
    # Section 4 of Mixed.md. Two successive vertical strips on the
    # kernel bundle, and singular terms vanish.
    l=c-r
    w=max(tau,default=0)
    initial=tau+(0,)*(n-2-len(tau)-len(beta))+tuple(-i for i in reversed(beta))
    def enlarge(lam):
        comp=tuple(w-x for x in reversed(lam))
        for b,j in strips(shape(comp)):
            yield (w,)*(n-2-len(b))+tuple(w-x for x in reversed(b)),j
    D=n*l-sum(tau)+sum(beta)
    out=[0]*(D+1)
    for gam,i in enlarge(initial):
        for end,j in enlarge(gam):
            alpha=shape([w,w]+[t for t in end if t>0])
            neg=shape([-t for t in end if t<0])
            for pos,val in enumerate(branch(n,l,alpha,neg)):
                out[pos+w+j]+=(-1)**(i+j)*val
    return tuple(out)


def evaluate(n,c,r,tau,beta,both=False):
    val=direct(n,c,r,tau,beta)
    if both:
        assert val==grass(n,c,r,tau,beta),(n,c,r,tau,beta)
    return val


def comparison(a,d,r,tau,defect,h):
    L=a-h
    b=a+d
    assert r%2==0 and a>=(h+1)*r+2*tau[0]+sum(tau)+sum(defect)+2*(r==2)
    assert tau.count(tau[0])>=h
    def P(s,c):
        total=()
        for j in range(s-L+1):
            beta=(r,)*(s-L-j)+defect
            val=evaluate(s-j,c,r,tau,beta, sum(beta)+sum(tau)<=5)
            total=add(total,mul(wedge(c,j),val),(-1)**j)
        assert all(v>0 for v in hw(total).values())
        return total
    left=right=()
    for s in range(L,a+1):
        x=mul(P(s,a),G(a,b-s))
        y=mul(P(s,b),G(b,a-s))
        assert includes(x,y)
        left=add(left,x)
        right=add(right,y)
    assert clean(right)==clean(direct(a,b,r,tau,(r,)*h+defect))
    print('a b r h additions deletions',a,b,r,h,tau,defect,'dimensions',sum(right),sum(left),flush=True)


if __name__=='__main__':
    count=0
    for n in range(4,8):
        for tau,beta in [((1,),()),((1,),(1,)),((1,1),()),((2,),(1,)),((1,),(2,))]:
            if len(tau)+len(beta)>n-2: continue
            c=max(5,n)
            val=evaluate(n,c,2,tau,beta,True)
            nu=tuple(2+x for x in tau)+(2,)*(n-2-len(tau)-len(beta))
            nu+=tuple(2-x for x in reversed(beta) if x<2)
            assert clean(val)==clean(ordinary(n,c,nu)),(n,c,nu)
            count+=1
    print('Grassmannian vs mixed incidence vs ordinary',count,flush=True)
    for args in [(10,2,2,(1,),(1,),1),(12,2,2,(1,1),(),2),(13,2,2,(1,1),(1,),2),
                 (11,1,4,(1,),(),1)]:
        comparison(*args)

