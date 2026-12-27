"""List arithmetic for both new types of groups."""
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-brackets"))
from budget import lists
assert __debug__


def check(d,ell,data,m1,m2):
    def sumif(fn): return sum(n*fn(s,t) for (s,t),n in data.items())
    k=sum(data.values())
    km=sumif(lambda s,t:s>0)
    n=sumif(lambda s,t:t==1)
    B=sumif(lambda s,t:max(0,t-2))
    L=sumif(min)
    h=sumif(lambda s,t:s)
    v=sumif(lambda s,t:t)
    vp=sumif(lambda s,t:t*(s==0))
    e=h+d-v
    g=h-ell
    D=2*g+d-e-ell
    a2=data.get((2,2),0)
    a3=data.get((3,2),0)
    w=sumif(lambda s,t:s==t+1)
    u=sumif(lambda s,t:s<t)
    x=k-ell
    y=g-n
    xm=km-ell
    m=m1+m2
    assert e>=0 and x>=xm>=0 and y>=xm
    assert D==2*x+y+B and 2*w<=2*g-y-xm and D<=3*x+a2+2*a3+4*B
    assert m1<=n and m2<=a2 and m1%(4*d)==m2%(4*d)==0
    kp=k-m
    assert kp-u<=g-xm-m and sumif(lambda s,t:d+t-s)-(d-1)*m1-d*m2+e==d*(kp+1)+m1
    W=y+xm-a2
    assert W>=0 and m<=g
    N=7*d+m1+kp-2*u if d%2 else 4*d+2*(w-m1)+m1
    assert N>=0
    core=2*m+W+kp+N+d
    pure=m+W+km+vp+2*d-1
    pol=W+km+vp+L-m2
    assert core<=(3*g+8*d if d%2 else 4*g-x-y-B+6*d)
    assert pure<=4*g+4*d-D+xm
    assert pol<=4*g+2*d-2*x-B-a2-a3
    assert 4*(max(core,pure,pol)-9*d)<=16*g-D


if __name__=="__main__":
    count=0
    for d in range(2,8):
        for g in range(4):
            for e in range(min(2*g+d+1,13*(d-1))):
                for ell in range(int(g>0),2*g+d-e+1):
                    for row in lists(g+ell,g+ell+d-e,ell):
                        data={}
                        for t,s in row: data[s,t]=data.get((s,t),0)+1
                        check(d,ell,data,0,0)
                        count+=1
        lists.cache_clear()
    print("small lists",count)
    rng=Random(4621)
    hit=0
    for _ in range(25000):
        d=rng.randrange(2,75)
        data={(2,1):rng.randint(1000,10**8),(2,2):rng.randint(1000,10**8)}
        for i in range(rng.randrange(9)):
            t=rng.randint(2,9)
            s=rng.randint(0,t+1)
            data[s,t]=data.get((s,t),0)+rng.randrange(10**5)
        want=rng.randrange(12*d)
        z=d-want+sum((s-t)*n for (s,t),n in data.items())
        if z>=0: data[1,2]=data.get((1,2),0)+z
        else: data[2,1]-=z
        marked=[rng.randrange(1,data[2,i]//(4*d)+1)*4*d for i in (1,2)]
        km=sum(n for (s,t),n in data.items() if s)
        ell=rng.randint(sum(marked),km)
        check(d,ell,data,*marked)
        hit+=1
    print("larger compressed lists with both groups",hit)
