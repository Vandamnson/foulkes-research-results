"""The maximal excess length and shortfall at the first uniform width."""
from comparison import shape,coef,horizontal,raw


def check(gamma):
    b=12
    n=b-1
    nu=(3,2,2,2,2)
    alpha=(b,)+nu
    beta=(b,)+gamma
    assert sum(gamma)==n and len(alpha)==b//2
    assert horizontal(alpha,b)==(nu,)
    lam=shape(b,n,alpha,beta)
    plus=shape(b,b,alpha,beta)
    mu=shape(b,n,nu,gamma)
    print('lambda',lam,'square',plus,'other deletion',mu)
    S=coef(n,alpha,beta)
    C=coef(b,alpha,beta)
    L=coef(n,nu,gamma)
    T=coef(b,alpha,(b,)+beta)
    print('source, square, second sum, target',S,C,L,T)
    assert 0<L<=C-S and T>S>0
    raw.cache_clear()


if __name__=='__main__':
    for y in ((11,),(10,1),(9,2)):check(y)
