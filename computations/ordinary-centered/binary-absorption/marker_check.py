"""Exact markerwise tests. The finite side has a Gaussian polynomial for the pure sites."""
from functools import cache
from itertools import permutations,product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'binary-asymptotics'))
from partition_shift import add_at,geom,den,shifted,scalar,signed_quotient,parts
from cluster import G
from full import ordinary,strips


@cache
def steps(mu):
    out=[]
    for k in range(1,mu[0]+1):
        for gamma in product(*(range(x//k+1) for x in mu)):
            s=sum(gamma)
            if not s:continue
            rest=tuple(sorted((x-k*y for x,y in zip(mu,gamma) if x>k*y),reverse=True))
            out.append((k,s,k if s==1 else 0,rest))
    return out


@cache
def alt(nu):
    out={}
    for pi in permutations(range(len(nu))):
        beta=[x+j-k for k,(x,j) in enumerate(zip(nu,pi))]
        if min(beta,default=0)<0:continue
        mu=tuple(sorted(filter(None,beta),reverse=True))
        sign=(-1)**sum(x>y for k,x in enumerate(pi) for y in pi[k+1:])
        out[mu]=out.get(mu,0)+sign
    return [(mu,v) for mu,v in out.items() if v]


def finite(l,c,deg):
    """Binary weights for finite l or l=None (remove count cutoff). Include 1-q."""
    zero=(0,)*(deg+1)
    one=(1,)+zero[1:]

    @cache
    def raw(n,mu,N):
        if N<0 or N>sum(mu) or n is not None and n<0:return zero
        if not mu:
            if n is None:return tuple(den(one,c))
            z=G(c,n)
            return (tuple(z)+zero)[:deg+1]
        out=list(zero)
        for k,s,b,rest in steps(mu):
            if s>c or N<b:continue
            p=geom(raw(None if n is None else n-k,rest,N-b),k)
            add_at(out,p,0,s)
            add_at(out,p,k*(c-s+1),-s)
        return signed_quotient(out,sum(mu))

    @cache
    def schur(nu,N):
        out=list(zero)
        for mu,v in alt(nu):add_at(out,raw(l,mu,N),0,v)
        assert min(out)>=0
        return out

    def crossed(nu,N):
        # Replace Y by qY. Degrees start at zero.
        out=list(zero)
        for beta,i in strips(nu):
            for rho,j in strips(beta):
                if i+j>N:continue
                add_at(out,schur(rho,N-i-j),sum(nu)-j,(-1)**(i+j))
        add_at(out,out[:],1,-1)
        return out
    return crossed


def expansion(i,deg):
    """P_{i,x} C_{h,x} with Y replaced by q^(i+1)Y. Log derivative in Y-degree."""
    zero=(0,)*(deg+1)
    unit=(1,)+zero[1:]

    @cache
    def mon(mu,h,N):
        if N<0 or N>sum(mu):return zero
        if not mu:
            return tuple(shifted(den(unit,h),h*(h-1)//2))
        out=list(zero)
        for k,s,b,rest in steps(mu):
            if b>N:continue
            z=mon(rest,h,N-b)
            add_at(out,geom(z,k),k*((i+1)*s-i),s)
            if s==1:
                add_at(out,z,k*(i+1),-1)
                add_at(out,z,k*i,-1)
            if k<=h:
                add_at(out,geom(mon(rest,h-k,N-b),k),i*k*s,(-1)**(k-1)*s)
        return signed_quotient(out,sum(mu))

    def coeff(nu,h,N):
        out=list(zero)
        for mu,v in alt(nu):add_at(out,mon(mu,h,N),0,v)
        if i>=1:assert min(out)>=0
        return out
    return coeff


def run(a,b,tails,cut,limit):
    pmax=max(map(sum,tails))
    assert max(nu[0] for nu in tails)<=a
    limit=min(limit,(a*b-pmax)//2)
    deg=limit+pmax
    inc=a-(pmax+cut)//2
    assert inc>0
    # i*inc+h*a <= limit+pmax is necessary. Work at exact integral count.
    index=deg//inc
    case=[(b,a),(a,b)]
    cap=[finite(None,c,deg) for l,c in case]
    both=[finite(l,c,deg) for l,c in case]
    restricted={}
    leading={}
    for nu in tails:
        restricted[nu]=[[[0]*(deg+1) for _ in range(cut+1)] for _ in case]
        leading[nu]=[[0]*(deg+1) for _ in case]
    products=0
    for i in range(index+1):
        # Depth required after shifting back is at most deg+i*pmax.
        # The additional shift il+hc+alpha >= 0 for these tests.
        pol=expansion(i,deg+i*pmax)
        for nu in tails:
            p=sum(nu)
            for h in range((deg-i*inc)//a+1):
                for N in range((p if i<=1 else min(p,cut))+1):
                    v=den(pol(nu,h,N),i)
                    products+=1
                    for o,(l,c) in enumerate(case):
                        shift=i*l+h*c+i*(i+1)//2-i*h+h
                        assert shift>=0
                        if N<=cut and i:
                            add_at(restricted[nu][o][N],v,shift-i*p,(-1)**(i+h))
                        if i+h==1:
                            add_at(leading[nu][o],v,shift-i*p,-1)
        del pol
    equal=total=high=off=pos=neg=tc=checks=zeros=0
    for nu in tails:
        p=sum(nu)
        actual=[]
        bothL=[]
        for o,(l,c) in enumerate(case):
            result=[0]*(deg+1)
            for N in range(p+1):
                direct=both[o](nu,N)
                add_at(result,direct)
                highpart=direct[:]
                add_at(highpart,cap[o](nu,N),0,-1)
                if N<=cut:
                    test=scalar(restricted[nu][o][N])
                    assert test==highpart,(a,b,nu,o,N,test,highpart)
                    checks+=len(test)
                else:
                    high+=sum(t!=0 for t in highpart)
            oracle=ordinary(l,c,nu)
            for m in range(nu[0],limit+1):
                assert result[m+p]==oracle[m]-oracle[m-1],(l,c,nu,m,result,oracle)
                tc+=1
            actual.append(result)
            bothL.append(scalar(leading[nu][o]))
        for m in range(nu[0],limit+1):
            delta=actual[0][m+p]-actual[1][m+p]
            L=bothL[0][m+p]-bothL[1][m+p]
            assert min(delta,L)>=0,(a,b,nu,m,delta,L)
            if p<a and m<2*a+1-2*p:
                assert delta==L
                equal+=1
            pos+=delta>L
            neg+=delta<L
            zeros+=L==0
            off+=delta!=L
            total+=1
    assert high>0 and off==pos+neg
    print((a,b),'tails',len(tails),'cut',cut,'products',products,'low coefficients',checks,
          'nonzero high',high,'oracle',tc)
    print('dominant',total,'support checks',equal,'zero leading',zeros,
          'difference from leading (+,-)',pos,neg,flush=True)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    run(8,9,[nu for p in range(2,7) for nu in parts(p)],2,29)
    run(6,8,[(4,4),(3,3,2),(3,2,2,1),(2,2,2,2)],1,19)
    run(7,8,[(3,3,3),(3,3,2,1),(4,3,2),(5,4)],2,22)
    run(9,11,[(5,5,2),(4,4,4),(3,3,3,3),(6,3,3)],2,34)

