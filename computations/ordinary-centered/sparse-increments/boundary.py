"""Test the first degree beyond (1), including the forced kernel."""
from blocks import partitions
from increments import ordinary,weight,schur,strips
from direct import centered
from paired import test,profiles,P

def check(n):
    a=n-1
    cases=bad=flat=0
    for m in range(n,2*n+1):
        for nu in partitions(2*n-m,m,min(3,a-2)):
            mu=(m,)+nu
            assert 2*n+m<=a*a
            actual=ordinary(n,a,(a*n-2*n,)+mu)-ordinary(a,n,(a*n-2*n,)+mu)
            free=centered(n,mu)-centered(n-1,mu)
            stable=sum(schur(beta,l,2,n) for beta in strips(mu,n)
                       for l in range(n//2+1))
            correction=int(len(mu)==2 and nu[0]%2==1)+int(mu==(n,n))
            assert actual==free-stable+correction>=0
            cases+=1
            bad+=free<stable
            flat+=not actual
    weight.cache_clear()
    return cases,bad,flat

def kernel(n):
    data=[]
    for y in range(n+1):
        cols,lost=test(n,3*n,n,y,unrestricted=True)
        assert lost==(y+1)//2+int(y==n)
        data.append((cols,lost))
    profiles.cache_clear();weight.cache_clear()
    return sum(v[0] for v in data),sum(v[1] for v in data)

if __name__=='__main__':
    print('n shapes negative-before-correction equal')
    for n in range(6,10):print(n,*check(n),flush=True)
    print('prime',P)
    print('n binary-columns kernel')
    for n in range(4,11):print(n,*kernel(n),flush=True)
