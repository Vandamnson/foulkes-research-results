"""Mixed scales with both signs. Riemann limits at a one-letter pivot, and clipping."""
from math import exp,expm1,log,comb,factorial
from fractions import Fraction
from random import Random
assert __debug__


def angular():
    # One positive pivot. A secondary positive count u and deficit count t
    # have geometric weights. The pivot exists precisely when u <= d+t.
    for sigma in [0.,.5,1.]:
        print('sigma %.1f. Mixed lattice relative errors for L=10^2,10^4,10^6'%sigma)
        for U in [lambda L:2.,lambda L:L**.5]:
            errors=[]
            for L in [100.,10000.,1000000.]:
                D=L/(1-sigma) if sigma<1 else L**2
                d=D-L
                R=U(L)
                V=1+L
                # Compare log product at site z=0.1, w=(-1.2,-0.7).
                exact=limit=0.
                for j in range(1,26):
                    x=1.2*j/R
                    y=.7*j/V
                    a=1/(-expm1(-x))
                    b=1/(-expm1(-y))
                    missing=exp(-x*(d+1))/(-expm1(-x-y))
                    exact+=.1**j/j*a*(b-missing)/(R*V)
                    limit+=.1**j/j*(a/R if R==2 else 1/(1.2*j))/(.7*j)
                    if L==100 and j==1:
                        # Check the truncation formula by direct positive summation.
                        ref=sum(exp(-t*y)*(1-exp(-(d+t+1)*x))*a for t in range(10000))
                        assert abs(ref-a*(b-missing))<1e-9
                errors.append(abs(exact/limit-1))
            assert errors[2]<errors[1]<errors[0] and errors[2]<.002
            print('%-9s'%('bounded' if R==2 else 'growing'),' '.join('%.8f'%x for x in errors))


def clip(a,q,d,A,N):
    D=d+Fraction(a,N)
    b=a+q
    rem=N*d+sum(A)-b*d
    assert rem<sum(A)
    for j in range(1,len(A)+1):
        t=Fraction(rem-sum(A[j:]),j)
        if A[j-1]>=t and (j==len(A) or t>=A[j]): break
    else: raise ValueError('threshold')
    assert sum(min(x,t) for x in A)==rem
    raw=[max(x-t,0) for x in A]+[0]
    J=2*d
    # This tests the rounding prescription, independent of the onset
    # for the large-degree multiplier theorem.
    diffs=[J*int((v-w)//J) for v,w in zip(raw,raw[1:])]
    rho=[sum(diffs[i:]) for i in range(len(A))]
    n=b-sum(rho)//d
    final=[x-y for x,y in zip(A,rho)]
    assert N<=n<=N+len(A)*(len(A)+1)
    assert min(final)>=0 and final==sorted(final,reverse=True)
    assert all(0<=z-min(x,t)<=len(A)*J for x,z in zip(A,final))
    assert all(x==z for x,z in zip(A,final) if x<=t)
    assert sum(final)-n*d==sum(A)-b*d
    return sum(v>t for v in A),sum(v==w for v,w in zip(A,A[1:]))


def rounding():
    rng=Random(3355)
    tests=ties=kept=0
    for d in [2,5,127,1234]:
        for a in [3000,10**5,10**8]:
            for q in range(1,5):
                for r in range(2,8):
                    for mode in range(12):
                        size=(a+q)*d+q*(a-d)
                        v=sorted([0]+[rng.randint(0,size) for i in range(r-1)]+[size])
                        A=sorted((j-i for i,j in zip(v,v[1:])),reverse=True)
                        if mode%2==0:
                            A[0]+=A[-1]-1
                            A[-1]=1
                        if mode%3==0 and r>=3:
                            A[0]+=A[-2]-A[-1]
                            A[-2]=A[-1]
                        A.sort(reverse=True)
                        used,tie=clip(a,q,d,A,rng.randint(1,a-1))
                        tests+=1
                        ties+=int(tie>0)
                        kept+=int(used<r)
    print('Exact clipped lists:',tests,'with ties:',ties,'retaining a full suffix:',kept)


if __name__=='__main__':
    rounding()
    angular()

