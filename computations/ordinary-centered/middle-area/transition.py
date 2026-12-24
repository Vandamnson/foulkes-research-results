"""Finite-cap mean equations for three leading rows. No plethysm approximations are input."""
from math import exp, expm1, log
assert __debug__


def evaluate(f, p):
    # Coordinates w, -s, -beta_3, log y, with a=f.
    # Group all weights with the same u2,u3 by summing i in (6).
    w, negs, nb, v=p
    x=exp(negs/f)
    q=exp(nb)
    y=exp(v)
    z=exp(w)
    weights=[1.]
    m0=[0.]
    m1=[0.]
    m2=[0.]
    for i in range(1,f+1):
        weights.append(weights[-1]*y/i)
        m0.append(m0[-1]+weights[-1])
        m1.append(m1[-1]+i*weights[-1])
        m2.append(m2[-1]+i*i*weights[-1])
    a=b=c=d=0.
    aa=ab=ac=ad=bb=bc=bd=cc=cd=dd=0.
    l=0.
    for j in range(f+1):
        lead=z*x**j
        scaled=j/f
        for k in range(f-j+1):
            term=lead*q**k
            r=f-j-k
            free=term/(1-term)
            mass=free+term*m0[r]
            curvature=mass+free*free
            mark=term*m1[r]
            a+=mass
            b+=scaled*mass
            c+=k*mass
            d+=mark
            aa+=curvature
            ab+=scaled*curvature
            ac+=k*curvature
            ad+=mark
            bb+=scaled**2*curvature
            bc+=scaled*k*curvature
            bd+=scaled*mark
            cc+=k*k*curvature
            cd+=k*mark
            dd+=term*m2[r]
            l+=term*(1+m0[r])
    return (a,b,c,d),[[aa,ab,ac,ad],[ab,bb,bc,bd],[ac,bc,cc,cd],[ad,bd,cd,dd]],l


def solve(h,r):
    mat=[row+[res] for row,res in zip(h,r)]
    for i in range(4):
        assert mat[i][i]>0
        mat[i]=[v/mat[i][i] for v in mat[i]]
        for j in range(4):
            if i!=j:
                mat[j]=[v-mat[j][i]*u for v,u in zip(mat[j],mat[i])]
    return [row[4] for row in mat]


def run(f,c,tau):
    n=f+1
    b=int(f*f/log(f))
    q=int(c*f)
    d=int(f*(log(log(f))+tau))
    assert min(d,q)>0
    target=n,b/f,q,d
    p=[-.5,-log(f),log(q/(q+n)),log(d/n)]
    def err(u):
        return max(abs(1-x/t) for x,t in zip(u,target))
    for _ in range(60):
        means,h,l=evaluate(f,p)
        if err(means)<1e-10:
            break
        dp=solve(h,[t-x for x,t in zip(means,target)])
        for j in range(32):
            pp=[x+2.**(-j)*v for x,v in zip(p,dp)]
            if max(pp[:3])<0 and pp[-1]<6 and err(evaluate(f,pp)[0])<err(means):
                p=pp
                break
        else:
            raise RuntimeError((p,target))
    assert err(means)<1e-10
    w,negs,nb,v=p
    X=f/(-negs)
    P=exp(exp(v))/(1-exp(nb))
    obs=(1+q/n)*exp(d/n)
    assert obs<=P+1e-8 and l<=n+1e-8 and b/n<=X+1e-8
    assert l<=exp(w)*P/(-expm1(negs/f))+1e-8
    return exp(-w),max(1,b*obs/n**2),max(1,(1+c)*exp(tau))


if __name__=="__main__":
    total=0
    print("a  c  tau   inverse saddle radius   product with D/n   limit")
    for c,tau in ((.5,-.75),(.5,-log(1.5)),(.5,.5),(1.,0.)):
        for f in (40,100,250):
            r,m,v=run(f,c,tau)
            print(f"{f:3d} {c:.1f} {tau:6.3f}      {r:.6f}             {m:.6f}      {v:.6f}")
            total+=1
    print("finite saddles within relative residual 1e-10",total)
