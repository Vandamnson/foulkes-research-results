"""Exercise the reversible labeling, the weight bounds and the integer cutoffs."""
from collections import Counter
from random import Random
from functools import cache
from itertools import product
from math import isqrt

def icbrt(a):
    l,r=0,1
    while r**3<=a:r*=2
    while l+1<r:
        m=(l+r)//2
        if m**3>a:r=m
        else:l=m
    return l

def psi(j):
    if j<3:return [(0,0),(1,0),(0,1)][j]
    return j%3,1+j//3-j%3

def back(x,y):
    if x>=3:
        i,r=divmod(x+1,4)
        assert r<3
        return i,3*y+r
    if x+y>=2:return 0,3*(x+y-1)+x
    return 0,x+2*y

def order(c):
    return sorted(range(9),key=lambda i:(-c[i],i))

def grade(g):
    return sum((i+j)*v for (_,i,j),v in g.items())

def diff(g):
    return sum((i-j)*v for (_,i,j),v in g.items())

@cache
def small(h,pos):
    q=h*h//500
    x1,x2,y1,y2=(2*h,3*h,0,h) if pos else (h,(3*h+1)//2,3*h,(7*h+1)//2)
    a=[]
    for i in range(x1,x2):
        if i%4!=2:continue
        for j in range(y1,y2):
            assert abs(i-j)>h and (i>j)==pos and i+j<5*h
            a.append((i,j))
            if len(a)==2*q:return tuple(a)
    raise AssertionError

def encode(a,g):
    # (bit,i,j) where bit means strictly positive Y degree.
    H=a//200
    d=sum(v for (k,i,j),v in g.items() if k)
    c=tuple(g[1,0,j] for j in range(9))
    b=tuple(g[0,0,j] for j in range(15))
    pi=order(c)
    assert sum(g.values())==a-2
    assert 100*sum(i*v for (k,i,j),v in g.items())<=a
    assert 100*sum(j*v for (k,i,j),v in g.items())<=101*a
    z=Counter()
    high=[]
    for (k,i,j),v in sorted(g.items()):
        if not i and not k and j<15:continue
        if not i:x,y=psi(pi.index(j) if j<9 else j)
        else:x,y=4*i-1+j%3,j//3
        assert x<=2 or x%4!=2
        if not k:assert x+y>=3
        if x+y>H:
            high.append((k,i,j,v))
            x,y=H-(H-2)%4-4*(len(high)-1),0
            assert 2*x>H
        assert (k,x,y) not in z
        z[k,x,y]=v
    assert sum(v for k,i,j,v in high)<200
    assert 1000*grade(z)<=400*d+454*a
    assert sum(z.values())+sum(b)==a-2
    return z,(d,c,b,tuple(high))

def decode(a,g,record):
    H=a//200
    h=icbrt(a)
    q=h*h//500
    d,c,b,high=record
    pi=order(c)
    picked=[]
    z=Counter({(0,0,j):v for j,v in enumerate(b) if v})
    for (k,x,y),v in g.items():
        assert x+y<=H and (k or x+y>=3)
        if x>2 and x%4==2:
            if 2*x>H:
                k0,i,j,v0=high[(H-x)//4]
                assert (k0,v0,y)==(k,v,0)
            else:
                assert v==1 and k==int(2*d>=a)
                picked.append((x,y))
                continue
        else:
            i,j=back(x,y)
            if i==0 and j<9:
                assert k
                j=pi[j]
        z[k,i,j]+=v
    if 2*d>=a:z[1,0,pi[0]]+=q
    assert len(picked)==q
    return z,tuple(sorted(picked))

def trial(a,g,rng,stat):
    h=icbrt(a)
    q=h*h//500
    z,record=encode(a,g)
    d,c,b,high=record
    bit=int(2*d>=a)
    e=sum(b)
    if bit:
        assert z[1,0,0]>q
        z[1,0,0]-=q
    else:
        assert e>q
        e-=q
    stat['records with cutoff replacements']+=int(bool(high))
    stat['profiles using '+('Y' if bit else 'pure')+' sites']+=1
    pos=diff(z)>=0
    stat['profiles with '+('positive' if pos else 'negative')+' choice']+=1
    arr=small(h,pos)
    for choice in [arr[:q],arr[q:],rng.sample(arr,q)]:
        zz=z.copy()
        for i,j in choice:
            assert not zz[bit,i,j]
            zz[bit,i,j]=1
        assert abs(diff(zz))>=q*h>=8 and sum(zz.values())+e==a-2
        assert 1000*grade(zz)<=400*d+464*a
        decoded,picked=decode(a,zz,record)
        assert decoded==g and picked==tuple(sorted(choice))
        stat['exact inverse checks']+=1
    return record

def sample(a,rng,k):
    H=a//200
    d=[0,a-2,a//2,a//2-1,rng.randrange(a-1)][k%5]
    g=Counter()
    if d:g[1,0,0]=d
    if d<a-2:g[0,0,0]=a-2-d
    X,Y=a//100-1,101*a//100
    def move(bit,i,j,count):
        nonlocal X,Y
        if not i+j:return
        v=min(count,g[bit,0,0],X//i if i else a,Y//j if j else a)
        if v:
            g[bit,0,0]-=v
            g[bit,i,j]+=v
            X-=i*v
            Y-=j*v
    if k%3:
        move(int(d>0),0,H*4,5)
        move(int(d>0),H,1,1)
    if k%7==0:
        move(int(d>0),0,9,a//10)
    for _ in range(40):
        i=rng.choice([0,0,0,1,2,3])
        move(rng.randrange(2),i,rng.randrange(24),rng.randrange(1,a//(900 if i else 350)))
    return +g

def numerical(stat):
    for j in range(10000):
        assert back(*psi(j))==(0,j)
        if j<9:assert 5*sum(sum(psi(i)) for i in range(j+1))<=(j+1)*(j+2)
        else:assert 5*sum(psi(j))<=2*(j+1)
        if j>=15:assert 5*sum(psi(j))<=2*j
    for e,D in product(range(501),range(8,601)):
        v=e//3
        l=e-v
        p=min(l+2*v,D-5-((D-5-l)%2))
        assert l-2*v<=p<=l+2*v and (p-l)%2==0 and D-p>=5
        assert p==l+2*v or D-p<=6
        stat['Clebsch-Gordan choices']+=1
    for k in range(14,62):
        for a in {10**k,10**k+1,(icbrt(10**k)+1)**3-1,9*10**k+47}:
            h=icbrt(a)
            H=a//200
            q=h*h//500
            assert h**3<=a<(h+1)**3 and (510*q)**3>=a*a and 500*h*q<=a
            assert 10*h<H and h*q>=8 and (h-8)*(h-2)>=32*q
            assert 40*q<a and 4*q<a-8
            assert q>1014*(2*a).bit_length()
            assert 5120*(isqrt((101*a+99)//100)+1)*(7*k//3+4)+65<a//20
            for d in [0,a//2,a-2]:
                assert 3*(400*d+464*a+6000)+4000*(a-d)<=5400*a
            for u in [0,1,a//100-1,a//100]:
                E=2*((H+u+2)//2)
                assert E>=u and 2*E-u>H and 300*E+90*a<=95*a
                stat['large integer parameter checks']+=1

if __name__=='__main__':
    rng=Random(15407)
    st=Counter()
    numerical(st)
    for k in range(1200):
        a=rng.randrange(10**6,3*10**6)
        g=sample(a,rng,k)
        record=trial(a,g,rng,st)
        # Modify an unrecorded group if possible, testing a second profile in one record.
        for (bit,i,j),v in list(g.items()):
            if i>0 and 5*i+j+1<a//200 and sum(n*t for (_,l,n),t in g.items())<101*a//100:
                gg=g.copy()
                gg[bit,i,j]-=1
                gg[bit,i,j+1]+=1
                assert record==trial(a,+gg,rng,st)
                st['distinct inputs with same record']+=1
                break
    for key,value in sorted(st.items()):print(key,value)
