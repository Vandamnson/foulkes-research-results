"""Packed integer construction for odd third parts and their strip projections."""
from collections import Counter
from functools import cache
from operator import add,sub
from check_three_height_one import G,bracket as B,plus,mul,neg,genuine
from check_third_hook import project



def unpack(u,b,K):
    # Signed digits at x^(K-2j), j=0,1,...
    out={}
    j=0
    mask=(1<<b)-1
    half=1<<(b-1)
    while u:
        n=((u+half)&mask)-half
        u=(u-n)>>b
        if n:out[K-2*j]=n
        j+=1
    return out


class Strip:
    def __init__(self,w,cutoff=None):
        self.w=w
        self.c=3*(w-1)//2 if cutoff is None else cutoff
        c=self.c
        top=3*c+3
        bits=self.bits=5*top+w+16
        self.raw=cache(self.raw)
        self.projected=cache(self.projected)
        self.profile=cache(self.profile)
        # Virtual and actual occupied slots, before adding empty slots.
        self.F=[]
        f=[[0]*(w+1) for _ in range(w+1)]
        f[0][0]=1
        for s in range(2,w+1):
            for j in range(1,s):
                for r in range(w,s-1,-1):
                    for k in range(1,r-s+2):
                        f[r][k]-=f[r-s][k-1]<<(bits*j)
        for l in range(top+1):
            if l:
                for s in range(1,w+1):
                    for r in range(s,w+1):
                        for k in range(1,r-s+2):
                            f[r][k]+=f[r-s][k-1]<<(bits*l)
            self.F.append([f[w][k]-f[w-1][k]+((f[w-2][k]-f[w-1][k])<<bits)
                           for k in range(w+1)])

        self.true=[]
        f=[[0]*(w+1) for _ in range(w+1)]
        f[0][0]=1
        for l in range(top+1):
            for s in range(1,min(l,w)+1):
                for r in range(s,w+1):
                    for k in range(1,r-s+2):
                        f[r][k]+=f[r-s][k-1]<<(bits*l)
            self.true.append([f[w][k]-f[w-1][k]+((f[w-2][k]-f[w-1][k])<<bits)
                              for k in range(w+1)])
        assert self.true[w-1:]==self.F[w-1:]

        # Multiply by prod_(j=0)^m (1-u q^j)^(-1) in each orientation.
        def sides(slots,virtual):
            out={}
            for m,p in enumerate(slots):
                if not virtual and m<3: continue
                nmax=min(top,(3*c+1 if virtual else 4*c+3)-m)
                if nmax<0: continue
                if virtual and m>=c:nmax=min(nmax,c-1)
                t=(p+[0]*(nmax+1))[:nmax+1]
                for j in range(m+1):
                    step=j*bits
                    for n in range(1,nmax+1):t[n]+=t[n-1]<<step
                for n,v in enumerate(t):
                    if virtual:
                        if m+n>=2*c:out[m,n]=v
                    elif n>=3:out[m,n]=v
            return out
        self.V=sides(self.F,True)
        self.actual=sides(self.true,False)

    def small(self,a,b):
        return unpack(self.actual[a,b]-self.actual[b,a],self.bits,a*b+self.w)

    def finite(self):
        w,c,bits=self.w,self.c,self.bits
        pairs=labels=0
        for a in range(3,2*c+2):
            for b in range(a+1,w if a<c else 4*c+4-a):
                if a*b<3*w:continue
                # Bias all centered digits, then test the top bit of each required digit.
                z=self.actual[a,b]-self.actual[b,a]
                L=(a*b-w)//2+w+1
                bias=(((1<<(bits*L))-1)//((1<<bits)-1))<<(bits-1)
                mask=(bias>>(bits*2*w))<<(bits*2*w)
                assert ((z-(z<<bits)+bias)&mask)==mask,(w,a,b)
                pairs+=1
                labels+=L-2*w
        print('finite pairs',pairs,'labels',labels,flush=True)

    def small_data(self,a):
        def char(b):
            t=self.small(a,b)
            return plus(t,*(mul({0:10**self.w},B(a*b-self.w+1-2*r))
                            for r in range(self.w)))
        return project(a,[char(b) for b in range(self.w,self.w+a+2)])

    def raw(self,M):
        w,c,b=self.w,self.c,self.bits
        N=M+2*c
        kappa=[c*i-i*(i-1)//2 for i in range(c)]
        shifts=[b*(kappa[-1]-x) for x in kappa]
        t=[(self.V[l,N-l]-self.V[N-l,l])<<shifts[l] for l in range(c)]
        # Invert the exterior generating function.
        for r in range(M):
            for i in range(1,c):t[i]-=t[i-1]<<(r*b)
        out=[]
        for l,v in enumerate(t):
            u=v>>shifts[l]
            assert (u<<shifts[l])==v
            a=unpack(u,b,l*(N-l)+w)
            assert all(a.get(-j)==p for j,p in a.items())
            out.append(a)
        return out

    def projected(self,i):
        return project(i,[self.raw(M)[i] for M in range(i+2)])

    def profile(self,i,M):
        if not i:
            f=self.raw(0)[0]
            return Counter({j+1:p-f.get(j+2,0) for j,p in f.items() if j>=0})
        P=self.projected(i)
        a=Counter()
        for u,p in P.items():
            top=max(p)+u*M
            if top<0:continue
            v=[p.get(top-u*M-k,0) for k in range(top+1)]
            r=(i-u)//2
            den=list(range(1,r+1))+list(range(1,i-r+1))
            den.remove(1)
            for j in den:
                for k in range(2*j,top+1):v[k]+=v[k-2*j]
            for k,x in enumerate(v):
                if x:a[top-k+1]+=x
        return a

    def test(self):
        from check_newton_tail import val
        C=0
        for M in (0,3):
            t=[]
            for l,p in enumerate(self.raw(M)):
                q=val(self.w,M+2*self.c,l)
                t.append(plus(q,*(neg(mul(G(M,l-j),d))for j,d in enumerate(t))))
                assert p==t[l],(self.w,M,l)
                C+=1
        print('Direct slot comparisons',C,flush=True)

def profile(p):
    return Counter({k+1:v-p.get(k+2,0) for k,v in p.items() if k>=0 and v!=p.get(k+2,0)})


def act(m,k,y,sign=1):
    p=m.copy()
    for l,v in y.items():
        if v:
            for j in range(abs(l-k)+1,l+k,2):
                p[j]+=sign*v
    return p


def repair(p,k):
    m=p.copy()
    y=Counter()
    for j in range(max(m,default=0),0,-1):
        if m[j]<0:
            t=-m[j]
            b=abs(j-k)+1
            y[b]+=t
            for a in range(abs(b-k)+1,b+k,2):
                m[a]+=t
    return y


@cache
def gauss(n,i):
    return profile(G(n,i))


class Rule:
    def __init__(self,w):
        self.S=Strip(w)
        self.w=w
        self.c=self.S.c
        d0,d1={
            11:({12:1},{-20:2,8:1}),
            13:({13:1},{-25:2,9:1}),
            15:({12:1,14:1},{20:3,-30:2,24:1,-28:1})
        }[w]
        self.baseline={}
        self.u={0:d0,1:d1}

    def y(self,i,M):
        Y=Counter({M*i+k:v for k,v in self.u.get(i,{}).items()})
        for b,k in self.baseline.get(i,[]):
            Y=act(Y,b,gauss(M+k,i))
        return Y

    def residual(self,i,M):
        z=self.c-i
        return act(act(self.S.profile(i,M),M-z,self.y(i-1,M),-1),z,self.y(i,M))

    def sample(self,i,ms):
        z=self.c-i
        for M in ms:
            y=repair(self.residual(i,M),z)
            for k,v in y.items():
                assert v>0 and k+i*(ms[0]-M)>0,(i,M,k)
                self.u.setdefault(i,Counter())[k-i*M]+=v

    def transfer(self,i,M):
        y=plus(*(mul(B(M*i+k),{0:v}) for k,v in self.u.get(i,{}).items()))
        return plus(y,*(mul(B(b),G(M+k,i)) for b,k in self.baseline.get(i,[])))

    def correction(self,i,M):
        z=self.c-i
        return plus(self.S.raw(M)[i],mul(B(z),self.transfer(i,M)),
                    neg(mul(B(M-z),self.transfer(i-1,M))))

    def data(self,i):
        return project(i,[self.correction(i,n) for n in range(i+2)])

    def setup(self):
        c=self.c
        self.M0=m=2*c+4
        self.baseline[2]={11:[(4,21)],13:[(1,15),(1,16)],15:[]}[self.w]
        self.baseline[3]={11:[(8,29)],13:[(16,30)],15:[(32,31)]}[self.w]
        for i in range(4,c-1):
            self.sample(i,[m,m+1,m+4,m+8,m+12])
        for i,p in self.u.items():
            assert 0<=i<c-1
            assert all(v>0 and i*m+k>0 and (k-self.w-c)%2==0 for k,v in p.items())
        for i,terms in self.baseline.items():
            assert 0<=i<c-1
            assert all(b>0 and k>=i and (b+i*(k-i)-self.w-c)%2==0 for b,k in terms)
        print('translated offsets',sum(map(len,self.u.values())),
              'copies',sum(sum(p.values()) for p in self.u.values()),flush=True)


def transform(row,C,steps):
    out=list(row[:C])
    rem=list(row[C:])
    for s in steps:
        out.extend(rem[:s])
        rem=list(map(sub,rem[s:],rem))
    assert not rem
    return out


def reduced(arr,den,h):
    z=arr[:]
    for j in range(2,h+1):
        z=list(map(sub,z+[0]*(2*j),[0]*(2*j)+z))
    for j in den:
        for k in range(2*j,len(z)):z[k]+=z[k-2*j]
        assert len(z)>2*j and not any(z[-2*j:]),(den,h,j)
        del z[-2*j:]
    return z

def certify(P,d,M0,par,cap):
    assert 0<=cap<=d
    assert all((k-par)%2==0 for p in P.values() for k in p)
    if d==0:
        assert genuine(P.get(0,{}))
        return 0,0
    # In one parity class each pole has order at most cap-1 at 1
    # and floor(cap/r) at a nontrivial primitive r-th root.
    # The steps combine 2 and 3 into 6 and include 6 again if cap>=6.
    rays=sorted({0,*range(d,-1,-2)})
    sectors=[(1,l,1,h,r) for l,h in zip(rays,rays[1:]) for r in range(h-l)]
    sectors.append((1,d,0,1,0))
    mix=[6]+list(range(4,cap+1)) if cap>=3 else []
    mix.reverse()
    steps=mix+[1] if d>=3 else [d]
    stepsY=mix[::-1]+[1] if d>=3 else steps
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
        V[u]=hi,a,den
    points=0
    for i,l,k,h,r in sectors:
        ax=2 if (d*i-l)%2 else 1
        ay=2 if (d*k-h)%2 else 1
        for x0 in range(ax):
            for y0 in range(ay):
                m0=i*x0+k*y0
                g0=l*x0+h*y0+r
                if (d*m0+par-g0)%2:continue
                forms={u:(u*m0-g0,(u*i-l)*ax,(u*k-h)*ay) for u in P}
                assert all(a*b>=0 and not (a%2 or b%2) for _,a,b in forms.values())
                def cut(col,inc):
                    C=M0 if inc else 0
                    for u,(e,a,b) in forms.items():
                        j=(a,b)[col]
                        if j>0:C=max(C,(len(V[u][1])-V[u][0]-e+j-1)//j)
                        if j<0:C=max(C,(max(P[u])+e)//(-j)+1)
                    return C
                cx=cut(0,i)
                cy=cut(1,k)
                sy=stepsY if k else []
                X=cx+sum(steps)
                Y=cy+sum(sy)
                points+=X*Y
                tables={}
                for u,(e,a,b) in forms.items():
                    hi,arr,den=V[u]
                    R=hi+e+max(0,a*(X-1))+max(0,b*(Y-1))
                    z=arr+[0]*max(0,R+1-len(arr))
                    for s in den:
                        for j in range(2*s,len(z)):z[j]+=z[j-2*s]
                    tables[u]=(z,hi+e,a,b)
                box=[]
                for x in range(X):
                    base=0
                    row=[0]*Y
                    for z,t,a,b in tables.values():
                        f=t+a*x
                        if f<0 and b<=0:continue
                        if b>0:
                            j=max(0,(-f+b-1)//b)
                            if j<Y:
                                row[j:]=map(add,row[j:],z[f+b*j:f+b*Y:b])
                        elif b<0:
                            length=min(Y,1+f//(-b))
                            if length>0:row[:length]=map(add,row[:length],z[f::b])
                        else:base+=z[f]
                    if base:row=[a+base for a in row]
                    for y in range(min(Y,M0)):
                        if m0+i*ax*x+k*ay*y>=M0:break
                        row[y]=0
                    if k==0 and m0+i*ax*x<M0:row=[0]*Y
                    assert len(row)==Y
                    box.append(transform(row,cy,sy))
                for j,col in enumerate(zip(*box)):
                    a=transform(col,cx,steps)
                    if a and min(a)<0:
                        v=min(a)
                        raise AssertionError((d,i,l,k,h,r,x0,y0,cx,cy,a.index(v),j,v))
    return len(sectors),points


def check(w,compare=False):
    R=Rule(w)
    print('width',w,'c',R.c,flush=True)
    R.S.finite()
    if compare:
        from check_occupied_ternary import slicez
        for a,b in [(3,w+1),(w-2,w-1),(w,w+1)]:
            assert R.S.small(a,b)==plus(slicez(b,a,w),neg(slicez(a,b,w)))
        print('Direct actual comparisons',3,flush=True)
        R.S.test()
        from check_newton_tail import f
        f.cache_clear()
    R.setup()
    n=0
    for d in range(3,R.c):
        P=R.S.small_data(d)
        count=certify(P,d,max(0,d+1-w),d*w-w,d)
        n+=count[1]
        print('small',d,*count,flush=True)
    for d in range(R.c):
        P=R.data(d)
        count=certify(P,d,R.M0,w+d,min(d,w-1))
        n+=count[1]
        print('strip',d,*count,flush=True)
    print('passed',w,'tested entries',n,flush=True)


if __name__=='__main__':
    import argparse,gc
    if not __debug__: raise RuntimeError('Enable assertions')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare',action='store_true',help='also compare to cycle-index character calculations')
    parser.add_argument('width',type=int,choices=[11,13,15],nargs='*',default=None)
    args=parser.parse_args()
    for w in args.width or (11,13,15):
        check(w,args.compare)
        gc.collect()
