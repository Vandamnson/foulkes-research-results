"""Laurent series tests for Partition-shift.md, via transverse monomials."""
from functools import cache
from itertools import product,permutations
from coefficients import weyl_table
from operators import parts,strips


def add_at(acc,vec,shift=0,scale=1):
    for j in range(max(-shift,0),min(len(vec),len(acc)-shift)):
        acc[j+shift]+=scale*vec[j]


def shifted(vec,k):
    out=[0]*len(vec)
    add_at(out,vec,k)
    return out


def geom(vec,k):
    # divide by (1-q^k)
    out=list(vec)
    for j in range(k,len(out)):
        out[j]+=out[j-k]
    return out


def den(vec,h):
    for k in range(1,h+1):
        vec=geom(vec,k)
    return vec


def scalar(vec):
    for k in range(2,len(vec)):
        vec=geom(vec,k)
    return vec


def signed_quotient(values,n):
    assert all(x%n==0 for x in values)
    return tuple(x//n for x in values)


def series(i,degree,transpose=False):
    """Return coefficients of P_i C_h after replacing X by X*q^(i+1)."""
    unit=(1,)+(0,)*degree

    @cache
    def mon(mu,h):
        if not mu:
            return tuple(shifted(den(unit,h),h*(h-1)//2))
        A=[0]*(degree+1)
        for k in range(1,mu[0]+1):
            for gamma in product(*(range(1+(min(x//k,1) if transpose else x//k)) for x in mu)):
                s=sum(gamma)
                if not s:continue
                v=tuple(sorted((x-k*y for x,y in zip(mu,gamma) if x>k*y),reverse=True))
                z=mon(v,h)
                # omega sends h_s[X^k] to (-1)^((k-1)s) e_s[X^k].
                wt=s*(-1)**((k-1)*s) if transpose else s
                # Symmetric algebra S[q^(-i) H_+/(1-q)] and both cross terms
                add_at(A,geom(z,k),k*((i+1)*s-i),wt)
                if s==1:
                    add_at(A,z,k*(i+1),-wt)
                    add_at(A,z,k*i,-wt)
                # Exterior series over H(X/q)/(1-q)
                if k<=h:
                    add_at(A,geom(mon(v,h-k),k),i*k*s,(-1)**(k-1)*wt)
        return signed_quotient(A,sum(mu))

    def coeff(nu,h):
        A=[0]*(degree+1)
        if transpose:
            nu=tuple(sum(x>=j for x in nu) for j in range(1,nu[0]+1))
        for pi in permutations(range(len(nu))):
            v=[x+j-k for k,(x,j) in enumerate(zip(nu,pi))]
            if min(v,default=0)<0:continue
            v=tuple(sorted(filter(None,v),reverse=True))
            add_at(A,mon(v,h),0,(-1)**sum(x>y for k,x in enumerate(pi) for y in pi[k+1:]))
        return A
    return coeff


def run():
    m=5
    max_B=56
    cases=[(7,8),(8,11),(9,14),(11,13),(12,17),(16,19),(20,22)]
    amin=min(a for a,b in cases)
    max_r=(max_B+m)//(amin-m)
    depth=max_B+(max_r+1)*m
    tails=[nu for j in range(2,m+1) for nu in parts(j) if nu[0]>=2]
    tables=[series(i,depth) for i in range(max_r+1)]
    baseline={}
    count=shift_count=negative_count=0
    C={}
    for nu in tails:
        n=sum(nu)
        # S=P_1-(1-q)P_0 C_1 at shift 2n
        s=tables[1](nu,0)
        v=tables[0](nu,1)
        add_at(s,v,n,-1)
        add_at(s,v,n+1)
        assert min(s)>=0 and not any(s[:2*n-n//2])
        baseline[nu]=s
        for i in range(max_r+1):
            # Check both estimates separately.
            for h in range(max(0,13-i)):
                if not i+h:continue
                pol=tables[i](nu,h)
                assert min(pol)>=0,(nu,i,h)
                lhs=shifted(pol,(h+2)*n)
                rhs=s
                for _ in range(h+3):rhs=geom(rhs,1)
                assert all(x<=2*y for x,y in zip(lhs,rhs)),(nu,i,h)
                count+=1
                r=i+h
                if r>=2:
                    alpha=i*(i+1)//2-i*h+h
                    extra=(2*r-i)*n+alpha
                    assert extra>=0
                    lhs=shifted(pol,extra)
                    assert all(x<=2*y for x,y in zip(lhs,rhs)),(nu,i,h,alpha)
                    shift_count+=1
                    negative_count+=alpha<0
    print('positive product and bound (3) checks',count,'through normalized degree',depth)
    print('corrected estimate checks',shift_count,'including negative alpha',negative_count)
    grand=all_changed=0
    print('parameters, profiles, individual comparisons, leading term mismatches, signs of the change')
    for a,b in cases:
        rmax=(max_B+m)//(a-m)
        total=changed=pos=neg=0
        for (nu,w1),(nu2,w2) in zip(weyl_table(b,a,tails),weyl_table(a,b,tails)):
            assert nu==nu2
            n=sum(nu)
            bound=min(max_B,(a*b-n)//2)
            # Keep m initial negative positions in all series.
            out=[0]*(max_B+m+1)
            for r in range(1,rmax+1):
                for i in range(r+1):
                    h=r-i
                    if h==i:continue
                    k=i*(i+1)//2-i*h+h-(i+1)*n+m
                    if k+min(i*b+h*a,i*a+h*b)>bound+m:continue
                    assert 0<=k+min(i*b+h*a,i*a+h*b)
                    key=nu,i,h
                    if key not in C:C[key]=den(tables[i](nu,h),i)
                    pol=C[key]
                    add_at(out,pol,k+i*b+h*a,(-1)**r)
                    add_at(out,pol,k+i*a+h*b,-(-1)**r)
                if r==1:
                    leading=[0]*len(out)
                    for j in range(a+1,b+1):
                        add_at(leading,baseline[nu],m+j-2*n)
                    assert out==leading,(a,b,nu)
                    leading=scalar(leading)
            out=scalar(out)
            for B in range(nu[0],bound+1):
                height=m+B
                actual=w1[height]-w1[height-1]-w2[height]+w2[height-1]
                assert actual==out[height],(a,b,nu,B,actual,out[height])
                assert actual>=0
                total+=1
                defect=actual-leading[height]
                changed+=defect!=0
                pos+=defect>0
                neg+=defect<0
        grand+=total
        all_changed+=changed
        print((a,b),len(tails),total,changed,(pos,neg))
    print('total comparisons',grand,'nonzero corrections',all_changed)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    run()

