"""Width ten at odd M, rows i=0 through 4. See ten-odd-low.txt."""
from functools import cache
from math import lcm
from check_newton_tail import G,B,g,plus,neg,mul,genuine
from check_third_hook import project
from check_height_two import diffs

M0=27
OFFSETS={49:20,53:27,55:9,57:36,59:10,61:35,63:12,65:23,67:11,69:13,71:1,73:5}


def transfer(i,M):
    if i==-1:return {}
    if i==0:return B(11)
    if i==1:return plus(B(M+7),B(M-15))
    if i==2:return mul({0:6},G(M+17,2))
    if i==3:return mul({0:7},G(M+23,3))
    if i==4:return plus(*(mul({0:n},B(4*M+e)) for e,n in OFFSETS.items()))
    raise ValueError(i)


@cache
def rows(M):
    N=M+26
    D=[]
    for i in range(5):
        a=plus(*(mul(G(N-I,i),g(i,10,I)) for I in range(11)))
        b=plus(*(mul(G(N-I,i-I),g(N-i,10,I)) for I in range(i+1)))
        D.append(plus(a,neg(b),*(neg(mul(G(M,i-j),d)) for j,d in enumerate(D))))
    return [plus(d,mul(B(13-i),transfer(i,M)),neg(mul(B(M-13+i),transfer(i-1,M))))
            for i,d in enumerate(D)]


def tables(i):
    seq=[rows(M0+n)[i] for n in range(i+2)]
    data=project(i,seq)
    assert all(e%2==0 for p in data.values() for e in p)
    B0=1+max(abs(e)//2 for p in data.values() for e in p)
    cut=B0+M0+1
    P=lcm(2,*range(1,i+1))
    D=max(1,i-2)
    lim=B0+3*i*(cut+P*(D+1))
    tab={}
    for u,p in data.items():
        a=(i-u)//2
        den=list(range(1,a+1))+list(range(1,i-a+1))
        den.remove(1)
        v=[p.get(2*(B0-j),0) for j in range(lim+1)]
        for d in den:
            for j in range(d,len(v)):
                v[j]+=v[j-d]
        upper=v[:]
        for j in range(1,len(v)):
            upper[j]-=upper[j-1]
        tab[u]=(v,upper)
    def value(mode,m,k):
        vals=0
        for u,(v,b) in tab.items():
            idx=B0+u*m-k
            if mode=='low':
                if idx>=1:vals+=b[idx-1]
                if idx+k>=0:vals+=(-1)**(k%2)*b[idx+k]
            elif idx>=0:
                vals+=(b if mode=='high' else v)[idx]
        return vals
    return value,cut,P,D


def sector(f,cut,P,D,tag,line=False):
    checked=0
    for sx,sy in ((0,0),(1,0),(0,1),(1,1)):
        if line and sy:continue
        X=range(cut,cut+P) if sx else range(cut)
        Y=range(cut,cut+P) if sy else range(1 if line else cut)
        for x in X:
            for y in Y:
                if not sx and not sy:
                    assert f(x,y)>=0,(tag,x,y,f(x,y))
                else:
                    table=[list(diffs([f(x+P*j,y+P*l) for j in range(1+D*sx)]))
                           for l in range(1+D*sy)]
                    for col in zip(*table):
                        assert min(diffs(list(col)))>=0,(tag,x,y,sx,sy,col)
                checked+=1
    return checked


def certify(i):
    if i==0:
        A=rows(M0)[0]
        assert A==rows(M0+1)[0] and genuine(A) and max(A)<2*M0-4
        p=0
        for e in range(0,max(A)+1,2):
            p=A.get(e,0)-A.get(e+2,0)-p
            assert p>=0
        assert p==0
        return 'paired'
    value,cut,P,D=tables(i)
    for m in range(3):
        v=rows(M0+2*m)[i]
        assert all(j%2==0 for j in v)
        top=max(v)//2
        p=0
        for k in range(top+1):
            a=v.get(2*k,0)-v.get(2*k+2,0)
            p=a-p
            assert a==value('all',m,k) and p==value('low',m,k)
        p=0
        for k in reversed(range(top+1)):
            p=v.get(2*k,0)-v.get(2*k+2,0)-p
            assert p==value('high',m,k)
    result=[]
    for mode,t0,b in [('all',0,0),('high',2,M0-2)]:
        cnt=0
        for t in range(t0,i):
            cnt+=sector(lambda x,y:value(mode,x+y,b+t*x+(t+1)*y),
                        cut,P,D,(i,mode,t))
        cnt+=sector(lambda x,y:value(mode,x,b+max(i,t0)*x+y),
                    cut,P,D,(i,mode,'last'))
        result.append(cnt)
    r=(M0+1)//4
    assert 4*r==M0+1
    cnt=0
    for k in range(r):
        cnt+=sector(lambda x,y:value('low',x,k),cut,P,D,(i,'low',k),line=True)
    cnt+=sector(lambda x,y:value('low',2*x+y,r+x),cut,P,D,(i,'low','last'))
    result.append(cnt)
    return cut,P,D,result


def run():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('Odd M >=',M0,'offsets',OFFSETS,flush=True)
    for i in range(5):
        print('row',i,certify(i),flush=True)


if __name__=='__main__':
    run()
