"""Projected multiplicities of the third-part-ten strip and tests for the high rows."""
from functools import cache
from check_newton_tail import G, val, plus, neg, mul, B
from check_third_hook import project
from check_height_two import diffs, minper, shift
from check_diagonal_layers import envelope
from math import factorial,lcm

@cache
def raw(M,i):
    return plus(val(10,M+26,i),*(neg(mul(G(M,i-j),raw(M,j))) for j in range(i)))

def expand(i,u,p,T,top,pair=False):
    a=(i-u)//2
    w=[p.get(top-x,0) for x in range(T+1)]
    den=list(range(1,a+1))+list(range(1,i-a+1))
    den.remove(1)
    for d in den:
        for x in range(2*d,T+1):
            w[x]+=w[x-2*d]
    if pair:
        for x in range(2,T+1):
            w[x]-=w[x-2]
    return w

# Fixed positive coefficients of the translated brackets in the certificate.
Y={4:{57:36,61:35,53:27,65:23,49:20,69:13,63:12,67:11,59:10,55:9,73:5,71:1},
5: {91:3,89:3,87:9,85:9,83:22,81:22,79:34,77:34,75:36,73:36,71:8,69:8},
6: {107:2,105:2,103:6,101:6,99:17,97:17,95:30,93:30,91:30,89:30},
7: {121:1,119:1,117:3,115:3,113:9,111:9,109:23,107:23,105:19,103:19},
8: {133:1,131:1,129:2,127:2,125:5,123:5,121:14,119:14,117:13,115:13},
9: {139:1,137:1,135:2,133:2,131:7,129:7,127:9,125:9},
10: {143:1,141:1,139:2,137:2,135:4,133:4},11: {145:1,143:1,141:2,139:2},12:{}}

def transfer(i,M):
    return plus(*({j:x for j in B(i*M+e)} for e,x in Y[i].items()))

def corrected(i,M):
    return plus(raw(M,i),mul(B(13-i),transfer(i,M)),neg(mul(B(M-13+i),transfer(i-1,M))))

@cache
def proj(i):
    return project(i,[corrected(i,m) for m in range(i+2)])

def certify(i,high):
    first=31
    data=proj(i)
    if not high:
        data={s:plus(shift(p,-2),neg(p)) for s,p in data.items()}
    T=5+max(abs(j) for p in data.values() for j in p)
    D=i-2
    periods={u:lcm(minper(i,u,p),4 if high else 2) for u,p in data.items()}
    P=lcm(*periods.values())
    scale=factorial(D)*P**D
    tabs={}
    cut=T+5
    for u,p in data.items():
        lim=max(2*T+periods[u]*(D+1),T+5*i*(cut+2*D+5))
        v=expand(i,u,p,lim,T,high)
        tabs[u]=(v,envelope(v,periods[u],2*T,D,P))
    def ap(u,t):
        assert t>=2*T
        z=0
        for a in reversed(tabs[u][1][t%2]):
            z=z*(t-2*T)+a
        return z
    approx=cache(ap)
    rays=sorted({1,*range(i,0,-2)})
    sectors=([(1,l,1,h,r-3,0) for l,h in zip(rays,rays[1:]) for r in range(h-l)]+[(1,i,0,1,-3,0)]
             if high else [(1,0,1,1,-2,3)])
    count=finite=0
    for a,l,b,h,r,g in sectors:
        forms={u:(T-r+u*g,u*a-l,u*b-h) for u in data}
        assert all(d*e>=0 for c,d,e in forms.values())
        for vx,vy in [(0,0),(1,0),(0,1),(1,1)]:
            X=range(cut,cut+2) if vx else range(cut)
            Y=range(cut,cut+2) if vy else range(cut)
            def fun(x,y):
                total=0
                for u,(c,d,e) in forms.items():
                    t=c+d*x+e*y
                    if t<0:continue
                    if d*vx or e*vy:
                        total+=approx(u,t)
                    else:
                        total+=scale*tabs[u][0][t]
                return total
            for x in X:
                for y in Y:
                    M=a*x+b*y+g
                    if M%2==0 or (l*x+h*y+r)%2:continue
                    if not vx and not vy:
                        if M<first:continue
                        v=sum(tabs[u][0][k] for u,(c,d,e) in forms.items() if (k:=c+d*x+e*y)>=0)
                        assert v>=0,(i,high,'finite',M,l*x+h*y+r,x,y,v)
                        finite+=1
                        continue
                    tab=[list(diffs([fun(x+2*j,y+2*k) for j in range(1+D*vx)])) for k in range(1+D*vy)]
                    for row in zip(*tab):
                        assert min(diffs(list(row)))>=0,(i,high,'infinite',M,l*x+h*y+r,l,h,x,y,vx,vy,row)
                    count+=1
    return T,P,finite,count

def direct():
    # Evaluate the two coefficient tests on actual characters, without projecting.
    from ten_even import layers
    count=0
    for M in [31,33,55]:
        for i in range(5,13):
            f=corrected(i,M)
            assert raw(M,i)==layers(M)[i]
            assert all(k%2==0 for k in f)
            def m(h):
                return f.get(h-1,0)-f.get(h+1,0)
            for j in range(-1,M-3,2):
                assert m(j+2)>=m(j)
                count+=1
            p=0
            for j in range(max(f)+1,M-3,-2):
                p=m(j)-p
                assert p>=0
                count+=1
    print('Unprojected checks for M=31,33,55:',count,flush=True)

def run():
    if not __debug__:
        raise RuntimeError('Use assertions')
    assert set(Y)==set(range(4,13)) and not Y[12]
    assert all(e>0 and e%2 and x>0 for row in Y.values() for e,x in row.items())
    finite=unbounded=0
    for i in range(5,13):
        for high in (False,True):
            t,p,f,u=certify(i,high)
            finite+=f
            unbounded+=u
            print(i,'upper' if high else 'lower',t,p,f,u,flush=True)
    print('Finite points',finite,'infinite grids',unbounded,flush=True)
    direct()
if __name__=='__main__':
    run()
