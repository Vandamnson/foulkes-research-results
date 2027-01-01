"""Independent direct multiplicity test and parameter checks for missing-scalar."""
from itertools import combinations_with_replacement,permutations
from functools import cache


def site(c,alpha,i):
    if not alpha:
        yield ()
        return
    for j in range(min(c,alpha[0]//i)+1):
        for rest in site(c-j,alpha[1:],i):yield (alpha[0]-i*j,)+rest


@cache
def weight(n,c,alpha):
    if sum(alpha)>n*c:return 0
    if n==0:return 1
    total=0
    for i in range(1,n+1):
        for rest in site(c,alpha,i):
            comp=(c*(n-i)-sum(rest),)+rest
            if comp[0]>=0:total+=weight(n-i,c,tuple(sorted(comp,reverse=True)[1:]))
    assert total%n==0
    return total//n


def pleth(n,c,tail):
    total=0
    r=len(tail)+1
    for perm in permutations(range(r)):
        exps=tuple(tail[i-1]+perm[i]-i for i in range(1,r))
        if min(exps)<0:continue
        neg=sum(perm[i]>perm[j]for i in range(r) for j in range(i+1,r))
        total+=(-1)**neg * weight(n,c,tuple(sorted(exps,reverse=True)))
    return total


def short():
    exceptions=0
    total=0
    for q,x in [(3,1),(3,2),(4,1)]:
        s=x+q
        a=s+q-2
        b=a+1
        B=b+x
        for l in range(1,s-1):
            for rest in combinations_with_replacement(range(1,q+1),l-1):
                nu=(q,)+rest[::-1]
                tail=(B,)+nu
                p=sum(nu)
                total+=1
                if x+p<s*q and p+2*x<=s*(s-3)+q-1:continue
                exceptions+=1
                S=pleth(a,b,tail)
                T=pleth(b,a,tail)
                assert T>=S
                print(a,b,(a*b-sum(tail),)+tail,S,T,flush=True)
    print('Short labels',total,'outside criterion',exceptions)


def parameters():
    checks=0
    for a in range(4,100):
        for q in range(4,a):
            for s in range(q,a):
                x=s-q
                d=x+2*q-a-1
                if d<2:continue
                j=d-1
                k=q-j
                for l in range(1,s):
                    w=3*j+l-1
                    if x+q+l-1+j>=k*(s-w):break
                    assert l<=s-3*j and k>=3
                    for i in range(min(x,j//2)+1):
                        s1=s-i
                        j1=j-2*i
                        k1=k+2*i
                        assert s1-(w-6*i)>=s-w
                        assert (s1-3)*q+2*(x-i)<=s1*(s1-3)
                        assert l<=s1-3
                        checks+=1
    print('Admissible small parameter envelopes for (8), steps',checks)


if __name__=='__main__':
    short()
    parameters()
