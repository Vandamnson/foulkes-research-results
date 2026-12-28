"""List products and linear ranges for a single unbounded parameter."""
from dataclasses import dataclass
from collections import Counter
from functools import lru_cache

@dataclass(frozen=True)
class Profile:
    # 0: v=L, r=b.  1: r=L, v=b.  2: Q=L, P=x, r=b.
    mode:int
    x:int
    b:int
    kind:int # 0 single, 1 step, 2 reflection

    def terms(self,L):
        x,b=self.x,self.b
        if self.mode==2:return b,x+L,(L-1,x-1)
        r,D=(b,x+L) if self.mode==0 else (L,x+b)
        return r,D,((x,), (x,x-1), (x,b-2))[self.kind]

    def starts(self):
        return 503-self.x-self.b

    def differences(self):
        return [1,2] if self.mode==1 else ([1,2] if self.b%2 else [2])

def profiles(S):
    for b in range(4,S+1):
        x=S-b
        yield Profile(0,x,b,0)
        if x:
            yield Profile(0,x,b,1)
            yield Profile(2,x,b,2)
    if S%2:
        for x in range(S-1):
            b=S-x
            yield Profile(1,x,b,0)
            if x and b>=x+3:yield Profile(1,x,b,1)
            if x>b-2:yield Profile(1,x,b,2)

def tasks(S):
    for a in profiles(S):
        # Z of a single, or with a zero second term, is genuine already.
        if a.kind and a.terms(1000)[2][1]>=1:yield a,'Z'
        if S>30 and a.kind==1:yield a,'F'
        for h in a.differences():yield a,'C'+str(h)

def lists(r,D,u,typ,L):
    v=D-u
    if typ=='G':r-=1
    if typ=='Z':
        if u==0:return None
        top=r+D-1
        den=(r-1,u-1,v-1)
        extras=(r+v-1,r+v)
    else:
        top=r+D
        den=(r,u,v-1)
        extras=(r+v,)
    high=max(den)
    assert min(den)>=0 and high>=L-2
    I=list(range(high-L+1,top-L+1))
    J=[j for a in den if a!=high for j in range(1,a+1)]
    for i in extras:
        if i>=L-2:I.remove(i-L)
        else:J.append(i)
    assert len(I)==len(J)
    return tuple(I),tuple(sorted(J))

def orders(a,task):
    # Returns the upper bound 2j <= nL+alpha and all terms
    # sign * q^((sL+c)/2) * (1-q) * prod_{i in I}(1-q^(L+i))/prod_{j in J}(1-q^j).
    def data(L):
        r,D,js=a.terms(L)
        typ='Z' if task=='Z' else 'F'
        I,J=lists(r,D,js[0],typ,L)
        d=L*len(I)+sum(I)-sum(J)
        cap=d+2-r if task[0]=='C' else d
        out=[]
        for side,u in enumerate(js):
            sign=(-1)**side
            I,J=lists(r,D,u,typ,L)
            shift=d-(L*len(I)+sum(I)-sum(J))
            if task[0]!='C':
                out.append((sign,shift,I,J))
                continue
            h=int(task[1])
            div=list(J)
            div.remove(h)
            out.append((sign,shift,I,tuple(div)))
            I,J=lists(r,D,u,'G',L)
            for i in range(h):out.append((sign,shift+2*(D+i),I,J))
        return cap,out
    cap,rows=data(1000)
    c1,more=data(1001)
    n=c1-cap
    alpha=cap-1000*n
    ret=[]
    for (sign,c,I,J),(s1,v,I1,J1) in zip(rows,more):
        assert sign==s1 and I==I1 and J==J1
        slope=v-c
        ret.append((sign,slope,c-1000*slope,I,J))
    return n,alpha,ret

def model(a,task,L):
    n,alpha,items=orders(a,task)
    cap=(n*L+alpha)//2
    arr=[0]*(cap+1)
    for sign,s,c,I,J in items:
        assert not (s*L+c)%2
        start=(s*L+c)//2
        if start>cap:continue
        H=[1]+[0]*(cap-start)
        J=list(J)
        if len(H)>1:H[1]=-1
        for j in J:
            for i in range(j,len(H)):H[i]+=H[i-j]
        for j in I:
            for i in range(len(H)-1,L+j-1,-1):H[i]-=H[i-L-j]
        for i,v in enumerate(H):arr[start+i]+=sign*v
    return arr
