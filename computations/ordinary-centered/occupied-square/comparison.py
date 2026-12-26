"""Compare the gain at the square with the second family of Pieri deletions."""
from pathlib import Path
import sys
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'hook-projection'))
from small import coef,parts,raw,direct
from finite import horizontal


def shape(b,n,x,y):
    z=tuple(b+u for u in x)+(b,)*(n-len(x)-len(y))+tuple(b-u for u in reversed(y))
    assert len(z)==n and z[-1]>=0 and sum(z)==n*b
    return tuple(i for i in z if i)


def test(b):
    n=b-1
    total=pos=ties=directs=0
    least=None
    for g in range(b):
        for gamma in parts(g,g//2,g):
            for k in range(g+1):
                for tail in parts(k,min(g//2,b-3-len(gamma)),k):
                    alpha=(b+g-k,)+tail
                    beta=(b,)+gamma
                    assert len(alpha)+len(beta)<=n
                    loss=0
                    for nu in horizontal(alpha,b):
                        L=coef(n,nu,gamma)
                        if b<=8:
                            assert L==direct(n,b,shape(b,n,nu,gamma),0)
                            directs+=1
                        loss+=L
                    total+=1
                    if b>8 and not loss:continue
                    S=coef(n,alpha,beta)
                    C=coef(b,alpha,beta)
                    if b<=8:
                        assert S==direct(n,b,shape(b,n,alpha,beta),0)
                        assert C==direct(b,b,shape(b,b,alpha,beta),0)
                        directs+=2
                    assert C>=S+loss,(b,alpha,gamma,C,S,loss)
                    if loss:
                        pos+=1
                        ties+=C==S+loss
                        if g==n:
                            example=(C-S-loss,alpha,gamma,C,S,loss)
                            least=example if least is None else min(least,example)
    print('b',b,'labels',total,'positive second sum',pos,'equalities there',ties,'direct comparisons',directs)
    if least:print('at g=b-1 minimum margin, alpha, gamma, C, S, second sum',least)
    raw.cache_clear()
    direct.cache_clear()


if __name__=='__main__':
    for b in range(4,11,2):test(b)
