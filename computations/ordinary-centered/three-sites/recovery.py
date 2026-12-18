"""Exact three-site polynomial tests over Z.

Two free binary vectors have independent radial indeterminates z_1,z_2.
The calculation is in Z[z_1,z_2]/(z_1^(H+1),z_2^(H+1)).
By binary homogeneity the terms of free degree |rho| at T=1 are
precisely the coefficient of T^(6E+|tau|). No ordered triple is skipped.
"""
from itertools import permutations,product
from math import comb,lcm
from random import Random
from collections import Counter
from fractions import Fraction

class Poly:
    def __init__(self,d):
        self.d={k:v for k,v in d.items() if v}
    def __eq__(self,b):
        return self.d==poly(b).d
    def __neg__(self):
        return Poly({k:-v for k,v in self.d.items()})
    def __add__(self,b):
        d=self.d.copy()
        for k,v in poly(b).d.items():d[k]=d.get(k,0)+v
        return Poly(d)
    __radd__=__add__
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,a):return (-self)+a
    def __mul__(self,b):
        if type(b)==int:return Poly({k:x*b for k,x in self.d.items()})
        d={}
        for (i,j),x in self.d.items():
            for (l,k),y in b.d.items():
                if i+l<=H and j+k<=H:
                    t=(i+l,j+k)
                    d[t]=d.get(t,0)+x*y
        return Poly(d)
    __rmul__=__mul__
    def __pow__(self,n):
        assert n>=0
        v=poly(1)
        for _ in range(n):v=v*self
        return v
def poly(x):return x if isinstance(x,Poly) else Poly({(0,0):x})

def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x==0:continue
        for j,y in enumerate(b):
            if y!=0:c[i+j]+=x*y
    return c

def power(a,n):
    b=[1]
    for _ in range(n):b=mul(a,b)
    return b

def det(v):
    if len(v)==1:return v[0][0]
    return sum((-1)**i*x*det(tuple(a[:i]+a[i+1:] for a in v[1:])) for i,x in enumerate(v[0]))

def pair(a,b):return a[0]*b[1]-b[0]*a[1]

def anchor(v,t,s):
    a,b,c=v
    d=pair(a,b)+pair(b,c)+pair(c,a)
    out=[d**t]
    bideg=[z[:2] for z in v]
    if t%2:
        for i,j in ((0,1),(1,2),(2,0)):
            out=mul(out,[x-y for x,y in zip(bideg[i],bideg[j])])
    k=s-3*(t%2)
    assert k>=2
    if k%2:
        out=mul(out,add(add(power(a[:2],3),power(b[:2],3)),power(c[:2],3)))
        k-=3
    if k:out=mul(out,power(add(add(power(a[:2],2),power(b[:2],2)),power(c[:2],2)),k//2))
    assert len(out)==s+1
    return out

def binary(v,exponents):
    l,k,z=exponents
    return [x*pair(*v)**z for x in mul(power(v[0][:2],l),power(v[1][:2],k))]

def trans(f,a):
    r=len(f)-1
    s=len(a)-1
    D=lcm(*(comb(s,j) for j in range(r+1)))
    return sum(((-1)**j)*(D//comb(s,r-j))*f[j]*a[r-j] for j in range(r+1))

def term(v,t,s,exps,cols,E):
    a,b,c,*free=v
    factor=pair(a,b)**(E-len(cols))*pair(b,c)**E*pair(c,a)**E
    if factor==0:return factor
    for h in cols:
        z=(a,b)+tuple(free[i] for i in h)
        factor=factor*det(tuple(i[:len(z)] for i in z))
    return factor*trans(binary(free,exps),anchor((a,b,c),t,s))

def quotient(exps,cols,t,s,E,rng,st):
    roots=((2,1),(1,-2),(-3,1))
    v1,v2=[tuple(rng.randint(-4,4) for _ in range(4)) for j in range(2)]
    free=[]
    for i,v in enumerate((v1,v2)):
        z=Poly({(i,1-i):1})
        free.append((z*v[0],z*v[1],v[2],v[3]))
    b0=roots[0]+(0,0)
    b1=roots[1]+(0,0)
    b2=tuple(x-free[0][j]-free[1][j] for j,x in enumerate(roots[2]+(0,0)))
    inp=(b0,b1,b2)+tuple(free)
    total=poly(0)
    for pi in permutations(range(5)):
        z=term(tuple(inp[i] for i in pi),t,s,exps,cols,E)
        if max(pi[:3])>2:
            assert z==0
            st['incorrect ordered terms killed by the ideal']+=1
        total+=z
    degree=sum(exps)+exps[-1]
    assert all(sum(k)>=degree for k in total.d)
    top=Poly({k:v for k,v in total.d.items() if sum(k)==degree})
    orig=0
    for w in permutations(free):
        g=trans(binary(w,exps),anchor(roots,t,s))
        for h in cols:g=g*det(tuple(w[i][2:2+len(h)] for i in h))
        orig+=g
    assert top==6*pair(*roots[:2])**(3*E)*orig
    st['formal recoveries']+=1
    st['nonzero recovered vectors']+=int(top!=0)
    st['nonzero recoveries with two-row tails']+=int(top!=0 and any(len(c)==2 for c in cols))
    st['nonzero terms above the recovered free degree']+=len(total.d)-len(top.d)

def numeric(exps,cols,t,s,E,rng,st):
    v=tuple(tuple(rng.randint(-5,5) for _ in range(4)) for i in range(5))
    a,b,c,*free=v
    if not pair(a,b):return
    val=term(v,t,s,exps,cols,E)
    def shift(v,h,k):
        return tuple((x,y,u+x*h+y*k,w+3*x-2*y) for x,y,u,w in v)
    assert val==term(shift(v,2,-3),t,s,exps,cols,E)
    z=tuple((x,y+3*x,u,w) for x,y,u,w in v)
    assert val==term(z,t,s,exps,cols,E)
    z=tuple((x,y,u,w-2*u) for x,y,u,w in v)
    assert val==term(z,t,s,exps,cols,E)
    # Direct rank-two substitution, independently of the larger minors.
    z=[tuple(x[j]-Fraction(pair(x,b)*a[j]+pair(a,x)*b[j],pair(a,b)) for j in (2,3)) for x in free]
    g=(pair(a,b)*pair(b,c)*pair(c,a))**E*trans(binary(free,exps),anchor((a,b,c),t,s))
    for h in cols:g*=det(tuple(z[i][:len(h)] for i in h))
    assert g==val
    st['direct rank-two and shear checks']+=1
    st['nonzero ordered values']+=int(bool(val))

def main():
    global H
    st=Counter()
    rng=Random(15406)
    # Extra determinant exponents, even and odd tau_2, unequal binary rows.
    for exps in ((3,2,0),(2,3,1),(4,2,0),(4,3,1)):
        H=max(exps[:2])+exps[2]
        for cols in ((),((0,),),((0,1),),((1,),(0,1)),((0,1),(0,1))):
            E=next(i for i in (2,4,6) if 2*i-len(cols)>H and i>=len(cols))
            for t in range(3):
                for extra in (0,1):
                    s=sum(exps[:2])+extra
                    quotient(exps,cols,t,s,E,rng,st)
                    for _ in range(3):numeric(exps,cols,t,s,E,rng,st)
    for k,v in sorted(st.items()):print(k,v)
if __name__=='__main__':main()

