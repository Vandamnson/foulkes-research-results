"""Verify (8), (11) and the uncapped bound at width n by independent characters."""
from characters import ordinary,partitions,centered,weight,strips,free

def test(n,s,mu):
    a=n-1
    L=sum(mu)
    assert mu[0]==n and L==2*n+s and 0<=s<=n-6
    def M(j,c):
        return ordinary(j,c,(j*c-L,)+mu)
    K=M(n,a)-M(a,a)
    C=M(a,n)-M(a,a)
    # A horizontal strip of n boxes leaves exactly mu[1:].
    assert list(strips(mu,n))==[mu[1:]]
    A=centered(n-1,mu[1:])
    B=centered(n-2,mu[1:])
    U=centered(n,mu)-centered(n-1,mu)
    defect=free(mu[2:]) if mu[1]==n else 0
    # The only width n constituent of h_n^2 is (n,n).
    square=defect if n%2==0 else 0
    exterior=defect-square
    assert K==U-(A-B) and C==B-exterior,(n,s,mu,K,U,A,B,C,exterior)
    assert A>=defect and U>=A-defect+square
    assert K-C==U-A+exterior>=0
    if n==10 and mu==(10,10,4):assert (M(a,n),M(n,a))==(4080,5568)
    return defect,square,exterior,K-C

def main():
    print('n s tests beyond-(1) loss double exterior zero min-gap')
    for n in range(6,11):
        for s in range(n-5):
            ans=[]
            outside=0
            for tail in partitions(n+s,n,3 if n<=8 else 2):
                mu=(n,)+tail
                assert len(mu)<=n-2
                ans.append(test(n,s,mu))
                outside+=int(len(mu[2:])<=s and sum(mu[2:])<=2*s)
            a,b,c,d=zip(*ans)
            print(n,s,len(ans),outside,sum(a),sum(b),sum(c),d.count(0),min(d),flush=True)
            weight.cache_clear()
if __name__=='__main__':main()
