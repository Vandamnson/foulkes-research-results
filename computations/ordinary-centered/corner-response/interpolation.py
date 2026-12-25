"""Follow finite examples of (5) by damped Newton steps. All calculations here are floating point."""
from math import exp,log,log1p,expm1
from collections import Counter
assert __debug__


def lin(A,b):
    n=len(b)
    mat=[list(r)+[v] for r,v in zip(A,b)]
    for i in range(n):
        assert mat[i][i]>0
        s=mat[i][i]
        mat[i]=[v/s for v in mat[i]]
        for j in range(n):
            if i!=j:
                v=mat[j][i]
                mat[j]=[y-v*x for x,y in zip(mat[i],mat[j])]
    return [r[-1] for r in mat]


def sites(n,nb,marked):
    for mask in range(2**nb):
        bits=tuple(mask>>i&1 for i in range(nb))
        for j in range(n+1-sum(bits)):
            for v in range(n+1-sum(bits)-j):
                den=1
                for p in range(n+1-sum(bits)-j-v if marked else 1):
                    if p:
                        den*=p
                    vector=(1,v/n,j)+bits+((p,) if marked else ())
                    yield vector,1/den,0 if p else (-1)**sum(bits)


def solve(n,B,C,H,P,cnt):
    marked=P>0
    target=(n,B/n,C)+H+((P,) if marked else ())
    tab=list(sites(n,len(H),marked))
    d=len(target)
    init=[0,n*log(B/(n+B)),log(C/(n+C))]+[log(h/(n-h)) for h in H]
    if marked:
        init.append(log(P/n))
    def first(u):
        b=exp(u[1]/n)
        r=exp(u[2])
        p=exp(u[-1]) if marked else 0
        vals=[exp(j) for j in u[3:3+len(H)]]
        L=exp(u[0]+p)/((1-b)*(1-r))
        for v in vals:
            L*=1+v
        means=[1,b/(1-b)/n,r/(1-r)]+[v/(1+v) for v in vals]+([p] if marked else [])
        var=[0,b/(1-b)**2/n**2,r/(1-r)**2]+[v/(1+v)**2 for v in vals]+([p] if marked else [])
        return L,means,var
    init[0]=log(n/first(init)[0])
    def get(u,t):
        if u[1]>=0 or u[2]>=0:
            return None
        L,m,v=first(u)
        g=[(1-t)*L*m[i]-target[i] for i in range(d)]
        J=[[(1-t)*L*(x*y+(v[i] if i==j else 0)) for j,y in enumerate(m)] for i,x in enumerate(m)]
        peak=0
        q=0
        for r,s,sg in tab:
            w=s*exp(sum(a*b for a,b in zip(r,u)))
            rho=sg*t*t*w
            if rho>=1:
                return None
            if rho>.5 and not r[2]:
                q+=t*w*rho/(1-rho)
            peak=max(peak,rho)
            x=t*w/(1-rho)
            for i,a in enumerate(r):
                if a:
                    g[i]+=x*a
                    for j,b in enumerate(r):
                        J[i][j]+=x*a*b/(1-rho)
        return sum((x/y)**2 for x,y in zip(g,target)),g,J,peak,q
    def refine(start,t):
        u=start
        e=get(u,t)
        assert e is not None
        for _ in range(30):
            if e[0]<1e-21:
                return u,e
            delta=lin(e[2],e[1])
            for i in range(40):
                s=2.**(-i)
                y=[a-s*b for a,b in zip(u,delta)]
                cand=get(y,t)
                if cand and cand[0]<e[0]:
                    u,e=y,cand
                    break
            else:
                raise AssertionError((target,t,e[0]))
        raise AssertionError("Newton iteration")
    u=init
    for i in range(13):
        t=i/12
        if not get(u,t):
            u=u[:]
            while not get(u,t):
                u[0]-=.05
        u,e=refine(u,t)
        assert e[0]<1e-21 and e[3]<1
        cnt["stationary points"]+=1
        cnt["symmetric weight above half"]+=e[3]>.5
        cnt["excess above one percent of count"]+=e[4]>n/100
    L,m,_=first(u)
    cnt["final radii above one tenth"]+=exp(u[0])>.1
    cnt["final radii below one tenth"]+=exp(u[0])<.1
    assert abs((m[1]*n)*(exp(-u[1]/n)-1)-1)<1e-10
    return exp(u[0]),L/n


if __name__=="__main__":
    cnt=Counter()
    for data in [(12,26,4,(4,3),0),(16,32,13,(7,5),0),(13,16,6,(7,2),8),
                 (12,9,2,(3,1),0),(12,28,10,(6,5),25),(10,10,4,(6,6),1)]:
        z,l=solve(*data,cnt)
        print(data,"final z, ell",round(z,6),round(l,6))
    for k,v in sorted(cnt.items()):
        print(k,v)
        assert v>0
