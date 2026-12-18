"""Compare the marked-site split and its leading term to the full capped character."""
from collections import Counter
from itertools import product
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'odd-cap'))
from verify import compact,reduce_degree,weight,extract,corrections
from mixed import perms
assert __debug__


@cache
def split_shifts(mu,rho,eta):
    # Full Weyl extraction, maintaining the boundary between X and Z.
    c=Counter()
    d=len(mu)
    for a,b,sgn in corrections(d+len(rho),len(eta)):
        v=tuple(i+j for i,j in zip(mu+rho+eta,a+b))
        if min(v)<0: continue
        for sub in product(*(range(1+(j>0)) for j in v)):
            p=tuple(i-j for i,j in zip(v,sub))
            t=compact(p[:d]),compact(p[d:d+len(rho)]),compact(p[d+len(rho):])
            c[t]+=sgn*(-1)**sum(sub)
    return tuple((x,z,y,h) for (x,z,y),h in c.items() if h)


@cache
def marked(n,k,F,x,z,y):
    """n pure sites, k marked. Newton recursion only in the marked sites."""
    if k==0: return 0 if z or y else weight(n,F,x,())
    if k>sum(z+y): return 0
    val=0
    for step in range(1,k+1):
        for u in product(*(range(i//step+1) for i in z+y)):
            if not any(u): continue
            s,t=u[:len(z)],u[len(z):]
            zz,yy=reduce_degree(z,s,step),reduce_degree(y,t,step)
            for m in product(*(range(i//step+1) for i in x)):
                if sum(m)+sum(s)-sum(t)>F: continue
                xx=reduce_degree(x,m,step)
                val+=(-1)**(step-1)*marked(n,k-step,F,xx,zz,yy)
    assert val>=0 and val%k==0
    return val//k


@cache
def tensor(n,F,x,factors):
    if not factors: return weight(n,F,x,())
    k,g=factors[0]
    val=0
    for u in product(*(range(t+1) for t in x)):
        w=weight(k,g,compact(u),())
        if w:
            val+=w*tensor(n,F,reduce_degree(x,u,1),factors[1:])
    return val


def dual_jt(lam,g):
    for sh,sgn in perms(len(lam)):
        k=tuple(x+y for x,y in zip(lam,sh))
        if not k or min(k)>=0:
            yield tuple((i,g) for i in k if i),sgn


def evaluate(n0,F,mu,rho,eta):
    v=sum(rho+eta)
    pieces=[]
    for r in range(v+1):
        k=v-r
        pieces.append(sum(sgn*marked(n0-k,k,F,x,z,y)
                          for x,z,y,sgn in split_shifts(mu,rho,eta)))
    assert sum(pieces)==extract(n0,F,mu+rho,eta)
    lead=0
    for l,p in dual_jt(rho,F-1):
        for r,q in dual_jt(eta,F+1):
            for x,z,y,sgn in split_shifts(mu,(),()):
                lead+=p*q*sgn*tensor(n0-v,F,x,l+r)
    assert lead==pieces[0],(n0,F,mu,rho,eta,pieces,lead)
    return pieces


def main():
    counts=Counter()
    for a,q,c,rho,beta in ((4,1,1,(1,),()),(5,1,1,(1,),(1,)),
                            (5,2,1,(1,),()),(5,1,3,(),()),
                            (6,1,1,(2,1),()),(6,1,1,(1,1),())):
        b=a+q
        for j in range(2,7):
            for i in range(2,j+1):
                mu=(j,i)
                if a*(b-c)+sum(beta)-sum(mu+rho)<j: continue
                S=evaluate(a,b-c,mu,rho,beta)
                T=evaluate(b,a-c,mu,rho,(c,)*q+beta)
                assert 0<=sum(S)<=sum(T)
                counts['pairs']+=1
                counts['ties']+=int(i==j)
                counts['source positive']+=int(sum(S)>0)
                counts['nonzero corrections']+=sum(int(x!=0) for x in S[1:]+T[1:])
                counts['changed by corrections']+=int(S[0]!=sum(S))+int(T[0]!=sum(T))
                counts['negative corrections']+=sum(int(x<0) for x in S[1:]+T[1:])
    for k,v in sorted(counts.items()): print(k,v)


if __name__=='__main__':
    main()
