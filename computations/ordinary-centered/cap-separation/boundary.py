"""Full ordinary weights on the new boundary, with independent computations of each step."""
from steps import compare,upper,ordinary,weight

def at(a,j,mu):
    p=a+j
    n=p+1
    L=3*a-2
    assert sum(mu)==L and mu[0]>=n and len(mu)<a
    if (a,j)==(18,6):
        from matching import repair
        from steps import skew
        assert repair(j,4,(2,2,2))==(2,(4,3,2,2))
        assert p==24 and mu==(28,24)
        assert skew(mu,(p,a+1)) and skew(mu,(p,a+4))
    S=ordinary(a,n,(n*a-L,)+mu)
    T=ordinary(n,a,(n*a-L,)+mu)
    K,C,X,H,B,M,gap=compare(a,a-4,j,upper(a,a-4,j),mu,True)
    print(a,n,(n*a-L,)+mu,S,T,T-S,K,C,gap,X,H,B,M,flush=True)
    assert T>=S and K>=C and (j or T-S==gap)
    weight.cache_clear()

if __name__=='__main__':
    print('a b diagram source target gap K C step X high available demand')
    for data in [(7,0,(9,6,3,1)),(7,1,(10,7,2)),(8,0,(11,11)),(8,1,(11,11)),
                 (9,3,(13,12)),(12,0,(18,16)),(18,0,(26,26)),(18,6,(28,24))]:
        at(*data)
