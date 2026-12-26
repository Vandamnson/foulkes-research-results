"""Two choices of old point and explicit target at the exceptional spectrum."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def moments(terms,n):
    row=[0]*4
    core=[0]*n
    rows={}
    for a,b,t in terms:
        assert t>0
        for i in a:
            row[i]+=t
        for i in b:
            core[i]+=t
        for x,y,_ in terms:
            if a==x and b!=y:
                assert len(set(b)^set(y))>1
            if a!=x:
                assert b!=y
        rows.setdefault(a,{})[b]=1
    assert sum(t for a,b,t in terms)==1
    return sorted(row,reverse=True),core,rank([r for a,r in rows.items() if len(a)==3])


def check(s):
    r=1-s
    q=2*s-1
    a,b=(0,1,2),(1,2,3)
    old=[((3,),(),r),(a,(0,0),Q(1,2)),(a,(1,1),q/2)]
    new=[((0,),(),r),(b,(0,0),r),(a,(0,1),q)]
    target=[((0,),(2,),r),(b,(0,0,2),r)]+[(a,(i,)*3,q/3) for i in range(3)]
    assert moments(old,2)==([s,s,s,r],[1,q],1)
    assert moments(new,2)==([s,s,s,r],[1,q],2)
    assert moments(target,3)==([s,s,s,r],[1,q,1],2)


def stabilizer():
    # Acting on the pure-cube sum modulo the cubic plane, together
    # with the condition that the low line and its orthogonal plane stay fixed.
    rows=[]
    for i in range(3):
        for j in range(3):
            e={}
            if (i==2)!=(j==2):
                e[0,i,j]=1
            word=tuple(sorted((i,j,j)))
            if word!=(0,0,2):
                if i==j:
                    for h in (0,1):
                        e[1,h]=3*((i==h)-(i==2))
                else:
                    e[2,i,j]=3
            rows.append(e)
    assert rank(rows)==8


if __name__=="__main__":
    vals={Q(i,n) for n in range(3,151) for i in range(n//2+1,n)}
    for s in vals:
        check(s)
    stabilizer()
    print("rational spectra",len(vals),"triple ranks before 1 after 2 target 2")
    print("rank modulo the cubic plane with line and complement fixed",8)
