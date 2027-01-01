"""Independent small-slot checks with rational Gelfand-Tsetlin matrices."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"critical-factor"))
from chains import root, chains, add, impose, swap, P

def basis(shape,wt):
    delta=4
    lam=tuple(x+delta for x in shape)
    vals=tuple(x+delta for x in wt)
    return [{ch:1} for ch in chains(lam,vals)]

def near(i,d,v):
    # Interchange slots of degrees d+1,d in that order.
    c=(-1)**d
    out={}
    k=0
    while v:
        t=v
        for _ in range(k+1):
            t=root(i+1,i,t)
        add(out,t,c)
        k+=1
        c=-c*pow(k*(k+1),-1,P)%P
        v=root(i,i+1,v)
    return out

def triangle(v):
    # u,h,p in this order, degrees 4,5,4.
    # Reverse unequal interchange on u,h.
    alt={}
    c=1
    j=0
    y=v
    while y:
        t=y
        for _ in range(j+1):
            t=root(1,2,t)
        add(alt,t,c)
        j+=1
        c=-c*pow(j*(j+1),-1,P)%P
        y=root(2,1,y)
    assert near(1,4,alt)==v
    g=add(root(1,2,v),alt)
    return add(swap(2,4,g),g,-1)

def U(v):
    z=root(2,1,root(1,3,v))
    return add({},z,-1)

for t,num,den in [(0,0,1),(1,3,1),(2,1,2)]:
    V=basis((2,t,-1-t),(0,1,0))
    sol=impose(V,triangle)
    assert len(sol)==1
    a=sol[0]
    b=U(a)
    assert b and not add(root(2,3,a),b,-num*pow(den,-1,P))
    assert not add(root(3,1,root(1,3,b)),b,-t*(t+2))
    print("cubic t",t,"multiplier",num,"/",den)

# Double section 3, h,p,a in this order. Keep the highest h,p line.
for l,t,num,den in [(1,0,-1,1),(1,1,2,1),(2,0,2,3),(2,1,-2,1)]:
    V=basis((l,t,-l-t),(1,0,-1))
    line=impose(V,lambda v:root(1,2,v))
    assert len(line)==1 and len(line[0])==1
    v=line[0]
    C=root(2,3,near(2,3,v))
    proj={z:c for z,c in C.items() if z[-2]==(5,4)}
    assert not add(proj,v,-num*pow(den,-1,P))
    bad=bool(root(2,3,root(1,3,v)))
    assert bad==((l,t)==(2,1))
    print("double",l,t,"compression",num,"/",den,"excluded",bad)

# Three distinct slots first, fourth slot a. Average the three operators.
for l,num,den in [(0,-1,1),(1,2,3)]:
    V=basis((l,0,0,-l-1),(0,0,0,-1))
    v,=[v for v in V if next(iter(v))[-2]==(4,4,4)]
    w=root(3,4,near(3,3,v))
    acc=dict(w)
    for i in (2,1):
        w=swap(i,4,w)
        add(acc,w)
    assert not add(acc,v,-3*num*pow(den,-1,P))
    print("distinct",l,"average",num,"/",den)
