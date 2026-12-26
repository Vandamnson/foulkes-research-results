"""Two selected coefficients by a direct permanent and ranks of the first variation."""
from functools import cache
from math import comb
from fractions import Fraction
from pathlib import Path
from runpy import run_path
rank=run_path(str(Path(__file__).resolve().parents[1]/'fixed-window'/'pivots.py'))['rank']


# Row and column vectors are (0,1), (1,y), (1,z), (1,0).
# Store the constant and first coefficient in z after setting y=1.
@cache
def perm(A,B):
    assert sum(A)==sum(B) and min(A+B)>=0
    if not any(A): return (1,0)
    i=next(t for t,n in enumerate(A) if n)
    p,q=0,0
    for j,m in enumerate(B):
        if not m or i==j: continue
        a=list(A); b=list(B)
        a[i]-=1; b[j]-=1
        u,v=perm(tuple(a),tuple(b))
        if i==0: x,y=-1,0
        elif j==0: x,y=1,0
        else: x,y=int(j==1)-int(i==1),int(j==2)-int(i==2)
        p+=m*u*x
        q+=m*(v*x+u*y)
    return p,q


def check(a):
    cnt=0
    for t in range(1,6):
        for s in (0,t+1,t+2):
            for C in range(t,a-s+1):
                for I in range(a-s-C+1):
                    norm=None
                    for J in range(s+t+1):
                        u,v=perm((s,C,I,a-s-C-I),(a-t-s,0,J,s+t-J))
                        assert u and (norm is None or norm==u)
                        norm=u
                        ref=Fraction(t,C-t+1)*(I-Fraction(a-s-t+1,s+t)*J)
                        assert v==ref*u,(a,t,s,C,I,J,u,v,ref,Fraction(v,u))
                        cnt+=1
    print('a',a,'direct determinants',cnt)


def multinomial(v):
    out=1
    left=sum(v)
    for n in v:
        out*=comb(left,n)
        left-=n
    return out


def words(r,t):
    if r==1:
        yield (t,)
        return
    for i in range(t+1):
        for w in words(r-1,t-i):yield (i,)+w


def system(r,d,t):
    vs=list(words(r,t))
    rows=[]
    for v in vs:
        w=(v[0]+d,)+v[1:]
        row={}
        for j,u in enumerate(vs):
            diff=tuple(x-y for x,y in zip(w,u))
            if min(diff)<0: continue
            b=multinomial(diff)*((t+d)*u[0]-t*w[0])
            if b: row[j]=b
        assert sum(c*multinomial(vs[j]) for j,c in row.items())==0
        rows.append(row)
    assert rank(rows)==len(vs)-1
    return len(vs)


if __name__=='__main__':
    for a in (11,15,19):check(a)
    for d in range(2,8):
        print('d',d,'system sizes with nullity one',[system(5,d,t) for t in range(1,d)])
