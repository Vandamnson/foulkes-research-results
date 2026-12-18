"""Exact expansion by sites carrying bounded letters, with two active alphabets."""
from functools import cache
from itertools import product
from collections import Counter
from pathlib import Path
import sys
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'odd-cap'))
sys.path.insert(0,str(base/'exterior-boundary'))
from verify import compact,weight,extract,reduce_degree,corrections,shifts
from marked import dual_jt
assert __debug__


@cache
def over(n,k,F,x,y,z,w):
    """Exterior weight with n unmarked and k marked modes at the full cap."""
    if n<0: return 0
    if k==0: return 0 if z or w else weight(n,F,x,y)
    if sum(z+w)<k or sum(x+y+z+w)+1<n+k: return 0
    val=0
    for j in range(1,k+1):
        for a in product(*(range(r//j+1) for r in z+w)):
            if not any(a): continue
            zz,ww=a[:len(z)],a[len(z):]
            Z,W=reduce_degree(z,zz,j),reduce_degree(w,ww,j)
            f=F-sum(zz)+sum(ww)
            for h in product(*(range(r//j+1) for r in x+y)):
                xx,yy=h[:len(x)],h[len(x):]
                if sum(xx)-sum(yy)>f: continue
                X,Y=reduce_degree(x,xx,j),reduce_degree(y,yy,j)
                val+=(-1)**(j-1)*over(n,k-j,F,X,Y,Z,W)
    assert val>=0 and val%k==0
    return val//k


@cache
def full_shifts(x,y,z,w):
    t=Counter()
    a,b,d=len(x),len(y),len(x+z)
    for p,q,sign in corrections(d,len(y+w)):
        hh=tuple(i+j for i,j in zip(x+z+y+w,p+q))
        if min(hh)<0: continue
        for ss in product(*(range(1+(s>0)) for s in hh)):
            vv=tuple(i-j for i,j in zip(hh,ss))
            t[compact(vv[:a]),compact(vv[d:d+b]),compact(vv[a:d]),compact(vv[d+b:])]+=sign*(-1)**sum(ss)
    return tuple((h,p) for h,p in t.items() if p)


@cache
def tensor(n,F,x,y,groups):
    if n<0: return 0
    if not groups: return weight(n,F,x,y)
    k,g=groups[0]
    acc=0
    for u in product(*(range(t+1) for t in x+y)):
        a,b=u[:len(x)],u[len(x):]
        f=weight(k,g,compact(a),compact(b))
        if f:
            xx,yy=reduce_degree(x,a,1),reduce_degree(y,b,1)
            acc+=f*tensor(n,F,xx,yy,groups[1:])
    return acc


def calc(n0,F,x,y,z,w):
    m=sum(z+w)
    pieces=[sum(coef*over(n0-m+r,m-r,F,*d)
                for d,coef in full_shifts(x,y,z,w)) for r in range(m+1)]
    ref=extract(n0,F,x+z,y+w)
    assert ref==sum(pieces)
    lead=0
    for left,p in dual_jt(z,F-1):
        for right,q in dual_jt(w,F+1):
            for a,b,h in shifts(x,y):
                lead+=p*q*h*tensor(n0-m,F,a,b,left+right)
    assert lead==pieces[0],(n0,F,x,y,z,w,lead,pieces)
    return ref,pieces


def cases():
    counts=Counter()
    shown=False
    for a,q,c,mu,beta in (
          (4,1,1,(3,1),(1,)),(5,2,1,(4,2),(1,)),(5,1,3,(3,2),(1,)),
          (5,1,3,(4,1),(2,)),(6,1,3,(4,2,1),(1,)),
          (6,1,1,(3,2,1),(1,1)),(5,1,3,(4,),(2,1))):
        b=a+q
        for i in range(mu[0],mu[0]+3):
            pos=(i,)+mu[1:]
            if a*(b-c)+sum(beta)-sum(pos)<i: continue
            assert 1+len(pos+beta)<=a
            st=[]
            for n0,F,neg in ((a,b-c,beta),(b,a-c,(c,)*q+beta)):
                values=[]
                for d in range(1,len(pos)+1):
                    for l in range(len(neg)+1):
                        x,z,y,w=pos[:d],pos[d:],neg[:l],neg[l:]
                        value,pieces=calc(n0,F,x,y,z,w)
                        counts['splits']+=1
                        counts['active deficits']+=int(bool(y))
                        counts['active and bounded deficits']+=int(bool(y and w))
                        counts['all four lists']+=int(bool(x and y and z and w))
                        counts['leading term changed']+=int(pieces[0]!=value)
                        counts['negative terms']+=sum(p<0 for p in pieces)
                        values.append(value)
                        if not shown and y and z and w and value>0 and value!=pieces[0]:
                            print('Example n,F,x,y,z,w:',(n0,F,x,y,z,w),'pieces',pieces,'value',value)
                            shown=True
                assert len(set(values))==1
                st.append(values[0])
            assert 0<=st[0]<=st[1]
            counts['ordinary pairs']+=1
            counts['positive sources']+=int(st[0]>0)
    for k,v in sorted(counts.items()): print(k,v)


if __name__=='__main__':
    cases()
