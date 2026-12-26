"""Compare the loss algebra with balanced-site multiplicities and Pieri."""
from increments import positive,coef,parts,raw
from finite import horizontal


def verify(g):
    b=2*(g+3)
    cnt=live=matched=0
    for gamma in parts(g,g,g):
        for k in range(g+1):
            for tail in parts(k,k,k):
                alpha=(b+g-k,)+tail
                L=sum(coef(b-1,nu,gamma) for nu in horizontal(alpha,b))
                assert L==positive(g,tail,gamma,True)
                D=positive(g,tail,gamma)
                assert D>=L
                if tail==gamma:
                    assert D>L
                    matched+=1
                cnt+=1
                live+=L>0
    print('g',g,'Pieri comparisons',cnt,'positive loss',live,'strict matched',matched)
    raw.cache_clear()


if __name__=='__main__':
    for g in range(2,8):verify(g)
