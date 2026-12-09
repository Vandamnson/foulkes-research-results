"""Odd exterior dimension at even widths 12, 14, 16. See even-width-odd.txt."""
from collections import Counter
from operator import add
from odd_width import Strip,Rule,B,G,mul,plus,gauss,transform,reduced


class Paired(Rule):
    def __init__(self,w):
        self.w=w
        self.c=c={12:17,14:19,16:23}[w]
        self.S=Strip(w,c)
        self.M0=2*c+5
        self.u={0:Counter({3:1,13:2,17:1} if w<16 else {1:1,15:3,23:1}),
                1:Counter({12:{9:1,-13:1,-21:1,-23:2,-29:1},
                           14:{23:1,19:2,-23:1,-25:1,-27:1,-33:1,-37:1},
                           16:{29:1,27:1,25:3,21:2,-23:3,-33:1,-43:1}}[w])}
        self.base={2:(8,{12:22,14:24,16:23}[w]),
                   3:{12:(20,29),14:(26,41),16:(44,35)}[w]}
        for i in range(4,c-1):
            for a in (0,2,6,12,24,50):
                self.flow(i,self.M0+a)
        for i,p in self.u.items():
            assert 0<=i<c-1 and all(e%2 and i*self.M0+e>0 and v>0 for e,v in p.items())
        assert all(b>0 and k>=i and i*(k-i)%2==0 for i,(b,k) in self.base.items())

    def y(self,i,M):
        if i in self.base:
            b,k=self.base[i]
            return Counter({j:b*v for j,v in gauss(M+k,i).items()})
        return Counter({i*M+e:v for e,v in self.u.get(i,{}).items()})

    def transfer(self,i,M):
        if i in self.base:
            b,k=self.base[i]
            return mul({0:b},G(M+k,i))
        return plus(*(mul(B(i*M+e),{0:v}) for e,v in self.u.get(i,{}).items()))

    def flow(self,i,M):
        # Choose offsets from examples. certify() verifies the entire half-line.
        p=self.residual(i,M)
        z=self.c-i
        v=0
        y=self.u.setdefault(i,Counter())
        for j in range(max(p,default=1),2*M-4,-2):
            v=p[j]-v
            if v<0:
                t=-v
                a=j-z+1
                assert a-2>=z
                y[a-i*M]+=t
                y[a-2-i*M]+=t
                for b in range(j-2*z,j,2):
                    p[b]+=t*(1+(b>j-2*z))
                v=0

def direct_modes(R,d):
    # Construct test values by Clebsch-Gordan before projecting the corrected row.
    vals={}
    for M in [R.M0,R.M0+2,R.M0+10]:
        p=R.residual(d,M)
        assert all(j%2 and j>0 for j in p)
        data={mode:Counter() for mode in ['all','low','high']}
        for h in range(max(p,default=1)//2+1):
            data['all'][h]=p[2*h+1]
            data['low'][h]=p[2*h+1]-data['low'][h-1]
        for h in reversed(range(max(p,default=1)//2+1)):
            data['high'][h]=p[2*h+1]-data['high'][h+1]
        vals[M//2]=data
    return vals

def sectors(d,mode):
    # m=m0+i*x+k*y, h=h0+l*x+j*y
    if mode=='low':
        for a in [0,1]:
            yield 2*a-1,a,4,2,1,0
        return
    t,b=(0,0) if mode=='all' else (2,-1)
    rays=sorted({t,*range(d,t,-2)})
    for l,j in zip(rays,rays[1:]):
        for r in range(j-l):
            yield 0,b+r,1,l,1,j
    yield 0,b,1,rays[-1],0,1

def certify(P,d,M0,cap,mode,direct):
    assert d>=1 and all((k-d)%2==0 for p in P.values() for k in p)
    mlim=M0//2
    if cap<=4:
        steps=[12]*(max(1,cap-1)+(mode!='all'))
    else:
        steps=[a*(1+a%2) for a in range(cap,3,-1)]+[6,12]
    stepsY=steps[::-1]
    V={}
    for u,p in P.items():
        r=(d-u)//2
        hi=max(p)
        a=[p.get(hi-t,0)for t in range(hi-min(p)+1)]
        den=list(range(1,r+1))+list(range(1,d-r+1))
        den.remove(1)
        if cap<d:
            a=reduced(a,den,cap)
            den=list(range(2,cap+1))
        assert not any(a[1::2])
        V[u]=(hi+u)//2,a[::2],den
    points=0
    for m0,h0,i,l,k,j in sectors(d,mode):
        forms=[]
        for u,(hi,arr,den) in V.items():
            forms.append((u,hi+u*m0-h0-(mode=='low'),u*i-l,u*k-j,1))
            if mode=='low':forms.append((u,hi+u*m0,u*i,u*k,(-1)**h0))
        assert all(a*b>=0 for _,_,a,b,_ in forms)
        def cut(col,inc):
            c=mlim-m0 if inc else 0
            for u,e,a,b,_ in forms:
                t=(a,b)[col]
                if t>0:c=max(c,(len(V[u][1])-e+t-1)//t)
                if t<0:c=max(c,e//(-t)+1)
            return c
        cx=cut(0,i)
        cy=cut(1,k)
        sy=stepsY if k else []
        X=cx+sum(steps)
        Y=cy+sum(sy)
        points+=X*Y
        tables=[]
        for u,e,a,b,sgn in forms:
            hi,arr,den=V[u]
            R=e+max(0,a*(X-1))+max(0,b*(Y-1))
            z=arr+[0]*max(0,R+1-len(arr))
            for s in den:
                for t in range(s,len(z)):z[t]+=z[t-s]
            if mode!='all':
                for t in range(1,len(z)):z[t]-=z[t-1]
            if sgn<0:z=[-v for v in z]
            tables.append((z,e,a,b))
        box=[]
        for x in range(X):
            base=0
            row=[0]*Y
            for z,t,a,b in tables:
                f=t+a*x
                if f<0 and b<=0:continue
                if b>0:
                    ix=max(0,(-f+b-1)//b)
                    if ix<Y:
                        row[ix:]=map(add,row[ix:],z[f+b*ix:f+b*Y:b])
                elif b<0:
                    length=min(Y,1+f//(-b))
                    if length>0:row[:length]=map(add,row[:length],z[f::b])
                else:base+=z[f]
            if base:row=[a+base for a in row]
            for y in range(min(Y,mlim-m0)):
                if m0+i*x+k*y>=mlim:break
                row[y]=0
            if k==0 and m0+i*x<mlim:row=[0]*Y
            assert len(row)==Y
            if m0+i*x<=max(direct):
                for m,vals in direct.items():
                    if k==0 and m!=m0+i*x:continue
                    yrange=range(Y) if not k else [m-m0-i*x]
                    for y in yrange:
                        if 0<=y<Y:
                            h=h0+l*x+j*y
                            assert row[y]==vals[mode][h],(d,mode,m,h,row[y],vals[mode][h])
            box.append(transform(row,cy,sy))
        for yy,col in enumerate(zip(*box)):
            a=transform(col,cx,steps)
            if a and min(a)<0:
                v=min(a)
                raise AssertionError((d,mode,m0,h0,i,l,k,j,cx,cy,a.index(v),yy,v))
    return points


def run(w):
    R=Paired(w)
    print('width',w,'c',R.c,'odd M >=',R.M0,flush=True)
    print('offsets',sum(map(len,R.u.values())),
          'copies',sum(sum(p.values()) for p in R.u.values()),flush=True)
    R.S.test()
    from check_newton_tail import f
    f.cache_clear()
    p=R.data(0)
    assert set(p)=={0} and all(e%2==0 for e in p[0])
    a=Counter({j+1:p[0].get(j,0)-p[0].get(j+2,0) for j in range(0,max(p[0])+1,2)})
    assert max(a)<2*R.M0-3
    v=0
    for j in range(1,max(a)+1,2):
        v=a[j]-v
        assert v>=0
    assert v==0
    print('row 0 paired',flush=True)
    total=0
    for i in range(1,R.c):
        P=R.data(i)
        direct=direct_modes(R,i)
        cnt=[certify(P,i,R.M0,min(i,w-1),mode,direct) for mode in ['all','high','low']]
        total+=sum(cnt)
        print('row',i,'ordinary upper lower',*cnt,flush=True)
    print('passed',w,'retained entries',total,flush=True)

if __name__=='__main__':
    import gc,sys
    if not __debug__:raise RuntimeError('enable assertions')
    for w in (list(map(int,sys.argv[1:])) or [12,14,16]):
        run(w)
        gc.collect()
