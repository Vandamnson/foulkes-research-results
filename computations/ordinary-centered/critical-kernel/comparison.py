"""Verify the two cap corrections, the binary exception and the next increment."""
import evaluation  # Set the sibling module search paths.
from blocks import partitions,coefficient
from direct import centered,ordinary,weight
from increments import strips,schur,sites
from collections import Counter

def G(i,j):
    # Direct weights of Sym^j Sym^i C^2, encoded by the second exponent.
    w=[[0]*(i*j+1) for t in range(j+1)]
    w[0][0]=1
    for k in range(i+1):
        for t in range(1,j+1):
            for z in range(k,k*t+1):w[t][z]+=w[t-1][z-k]
    return w[j]

def binary(a,m):
    # G(a+1,a-3) G(a-2,1) has highest exponent ab-2a-5.
    vals=G(a+1,a-3)
    j=m-(a+1)
    return (vals[j] if 0<=j<len(vals) else 0)-(vals[j-a+1] if 0<=j-a+1<len(vals) else 0)

def check(n):
    a=n-1
    stats=Counter()
    for m in range(n,2*n+2):
        for tail in partitions(2*n+1-m,m,3):
            mu=(m,)+tail
            assert m+sum(mu)<=a*a
            def M(j,c):
                return ordinary(j,c,(j*c-sum(mu),)+mu)
            diff=M(n,a)-M(a,n)
            free=centered(n,mu)-centered(n-1,mu)
            source=sum(schur(beta,l,2,n+1) for beta in strips(mu,n)
                       for l in range((n+1)//2+1))
            lost=int(len(mu)<=2)+int(mu==(n+1,n))
            extra=int(mu in [(n+2,n-1),(n+1,n-1,1),(n,n-1,2)])
            via_pieri=sum(int((n-1,2)==v) for v in strips(mu,n))-sum(
                int((n-2,2)==v) for v in strips(mu,n+1))
            assert extra==via_pieri
            assert diff==free-source+lost+extra>=0,(n,mu,diff,free,source,lost,extra)
            stats['tests']+=1
            stats['corrected']+=free<source
            stats['flat']+=diff==0
            if tail==(2,1):
                assert diff==binary(a,m)
                stats['exception']=diff
            # Increment at r=a+2, D=n. Remove h_n and s_(n-2,2)
            # from the residual character for the inner cost.
            r=n+1
            K=M(r,a)-M(n,a)
            C=M(a,r)-M(a,n)
            lower=cost=0
            for beta in strips(mu,r):
                t=sum(schur(beta,l,2,n) for l in range(n//2+1))
                lower+=t-int(beta==(n,))
                cost+=t-int(beta==(n,))-int(beta==(n-2,2))
            assert K>=lower>=C==cost>=0,(n,mu,K,lower,C,cost)
            stats['next']+=K>C
    print(n,*(stats[k] for k in ('tests','corrected','flat','exception','next')),flush=True)
    sites.cache_clear();weight.cache_clear()

def check_binary(a):
    count=0
    for m in range(2,(a*(a+1)-3)//2+1):
        lam=(a*(a+1)-3-m,m,2,1)
        left=ordinary(a,a+1,lam)
        right=ordinary(a+1,a,lam)
        if m==2*a:
            if a==6:assert (left,right)==(31,35)
            print('  exceptional',lam,left,right)
        diff=right-left
        assert diff==binary(a,m)>=0,(a,m,diff,binary(a,m))
        count+=1
    print(a,count,flush=True)
    weight.cache_clear()

def endpoints():
    cases=0
    for n in range(4,110):
        for d in (n,n+1):
            p=n-1
            assert coefficient(d,p,p,1)==-2**d+(-1)**d*2**(p-1)<0
            assert coefficient(d,p,p-1,1)==-(p-2)*2**d+(-1)**d*((p+1)*2**(p-2)+2*(p==3))
            if n>=5 or d==5:assert coefficient(d,p,p-1,1)<0
            cases+=2
    print('endpoints evaluated',cases)

if __name__=='__main__':
    endpoints()
    print('n tests negative-before-correction equal gap-at-exception strict-next')
    for n in range(7,10):check(n)
    print('a binary-cases')
    for a in range(4,10):check_binary(a)
