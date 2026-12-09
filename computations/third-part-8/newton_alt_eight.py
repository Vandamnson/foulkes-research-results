"""Even gaps for every three-row shape of third part eight."""
from check_occupied_ternary import slicez
from check_newton_tail import G, P, B, val, plus, mul, neg, genuine
from functools import cache
from check_diagonal_layers import envelope
from check_height_two import diffs, minper
from check_third_hook import project
from math import lcm, factorial
def aschar(d):
    return plus(*({j:c for j in B(i)} for i,c in d.items()if c))
def strip(A,N):
 d=len(A); M=N-2*d
 Z=[{}for _ in range(d+1)]
 E=[{0:1}]
 for h in range(d):
  for z in range(1,h+2):
   val=E[h+1-z]
   if h-1>=z:val=plus(val,neg(E[h-1-z]))
   Z[z]=plus(Z[z],mul(A[d-h-1],val))
  m=M+2*h+1
  for r in (m,-m):E=[plus(p,q)for p,q in zip(E+[{}],[{}]+[mul(e,{r:1})for e in E])]
 return Z[1:]

@cache
def layers(M):
 N=M+20
 A=[]
 for i in range(8):A.append(plus(val(8,N,i),*(neg(mul(P(N,i,j),p))for j,p in enumerate(A))))
 return strip(A+[{},{}],N)
tab={
10:{10:1},9:{-12:1,6:1},
8:{-16:1,-12:2,-8:6,0:1,4:1,8:5,16:1,20:2,24:3},
7:{22:2,24:2,28:6,30:1,32:4,34:2,36:6,40:3},
6:{42:12,46:8,48:3,50:5,54:2},
5:{54:4,56:3,58:7,60:2,62:3,66:1},
4:{64:6,66:1,68:5,70:1,72:1,76:1},
3:{72:2,74:2,76:1,80:1},
2:{78:1,82:1}}
@cache
def corrected(M,A=4,H=9):
 d=layers(M).copy()
 for z in range(10,1,-1):
  y=aschar({e+(10-z)*M:v for e,v in tab[z].items()})
  if z==8:y=plus(y,*([mul(G(M-H,2),B(2))]*A))
  d[z-1]=plus(d[z-1],mul(B(z),y))
  d[z-2]=plus(d[z-2],neg(mul(B(M-z+1),y)))
 return d

def small(a,N):
    z=plus(slicez(N-a,a,8),neg(slicez(a,N-a,8)))
    return plus(z,aschar({a*(N-a)-8-2*r+1:20 for r in range(8)}))

def family(z,m):
    return corrected(m)[z-1] if z>0 else small(-z,m+20)

def certify(z):
    c=10-z if z>0 else -z
    seq=[family(z,m)for m in range(20,20+c+2)]
    if not c:
        assert seq[0]==seq[1] and genuine(seq[0])
        return 'constant'
    data=project(c,seq)
    M=2+max(abs(i) for p in data.values() for i in p)
    D=max(c-2,0)
    periods={u:minper(c,u,p) for u,p in data.items()}
    P=lcm(*periods.values())
    scale=factorial(D)*P**D
    tabs={}
    for u,p in data.items():
        a=(c-u)//2
        lim=max(2*M+periods[u]*(D+1),M+4*c*(M+2*D+5))
        v=[p.get(M-i,0) for i in range(lim+1)]
        den=list(range(1,a+1))+list(range(1,c-a+1))
        den.remove(1)
        for d in den:
            for i in range(2*d,len(v)):
                v[i]+=v[i-2*d]
        low=envelope(v,periods[u],2*M,D,P)
        tabs[u]=(v,low)
    count=0
    rays=sorted(set([0]+list(range(c,-1,-2))))
    sectors=[(1,l,1,h,r) for l,h in zip(rays,rays[1:]) for r in range(h-l)]
    sectors.append((1,c,0,1,0))
    @cache
    def approx(u,k):
        assert k>=2*M
        result=0
        for a in reversed(tabs[u][1][k%2]):
            result=result*(k-2*M)+a
        return result
    # Fully finite boxes, one infinite coordinate, or both.
    cut=M+2
    for i,l,k,h,r in sectors:
        def exact(x,y):
            return sum(v[t] for u,(v,_) in tabs.items()
                       if (t:=M-r+(u*i-l)*x+(u*k-h)*y)>=0)
        for x in range(cut):
            for y in range(cut):
                assert exact(x,y)>=0,(z,i,l,k,h,r,x,y)
        for vx,vy in [(1,0),(0,1),(1,1)]:
            X=range(cut,cut+2) if vx else range(cut)
            Y=range(cut,cut+2) if vy else range(cut)
            active={u for u in data if (u*i-l)*vx or (u*k-h)*vy}
            def mu(x,y):
                total=0
                for u,(v,_) in tabs.items():
                    t=M-r+(u*i-l)*x+(u*k-h)*y
                    if t<0:
                        continue
                    if u in active:
                        total+=approx(u,t)
                    else:
                        total+=scale*v[t]
                return total
            for x in X:
                for y in Y:
                    table=[list(diffs([mu(x+2*ix,y+2*iy)
                                      for ix in range(1+D*vx)]))
                           for iy in range(1+D*vy)]
                    for col in zip(*table):
                        assert min(diffs(list(col)))>=0,(z,i,l,k,h,r,x,y,vx,vy)
                    count+=1
    return M,P,count



def finite():
    count=0
    for N in range(8,40,2):
        for a in range(3,N//2):
            b=N-a
            if a*b<24:continue
            z=plus(slicez(b,a,8),neg(slicez(a,b,8)))
            assert all(z.get(i,0)>=z.get(i+2,0) for i in range(a*b-23)),(N,a)
            count+=1
    print('Direct pairs below N=40',count,flush=True)
    for N in (40,42):
        M=N-20
        for a in range(10,N//2):
            Q=lambda z:plus(G(M,a-10+z),neg(G(M,a-10-z)))
            Z=plus(*(mul(v,Q(i+1)) for i,v in enumerate(layers(M))))
            direct=plus(slicez(N-a,a,8),neg(slicez(a,N-a,8)))
            assert Z==direct
            assert genuine(plus(Z,neg(plus(*(mul(v,Q(i+1)) for i,v in enumerate(corrected(M)))))))
            for z in range(2,11):
                T=plus(mul(B(M-z+1),Q(z-1)),neg(mul(B(z),Q(z))))
                u=a-10
                assert T==plus(mul(B(u),G(M+1,M-u-z+1)),neg(mul(B(M-u),G(M+1,u-z+1))))
                assert genuine(T)
    print('Sample strip identities and transfers passed',flush=True)
def run():
    if not __debug__:raise RuntimeError('Use assertions')
    finite()
    for z in list(range(10,0,-1))+list(range(-3,-10,-1)):
        print(z,certify(z),flush=True)
if __name__=='__main__':run()
