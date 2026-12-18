"""Check ordinary plethysm on flat bases, including very small residual degrees."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import mixed,mixed_weight,direct
assert __debug__


def labels(a,q,c,r,beta):
    d=a-c
    m=a*(d+q)+sum(beta)
    for z in (0,m//(2*r)):
        t=m-z
        alpha=tuple(t//r+(i<t%r)+z*(i==0) for i in range(r))
        yield alpha
    if m%2==0 and m>=2*r:
        yield (m-2*(r-1),)+(2,)*(r-1)


def test():
    print('a q c    alpha         beta      S       T')
    count=positive=strict=parity=directs=0
    for a in range(4,11):
        for q in range(1,3):
            for r in (2,3):
                if q==2 and a>6: continue
                for d in range(min(a,4)+1):
                    c=a-d
                    for beta in [(),(c,),(c//2,)]:
                        if beta and (a>5 or q>1 or not beta[-1]): continue
                        for alpha in dict.fromkeys(labels(a,q,c,r,beta)):
                            b=a+q
                            lam=tuple(c+x for x in alpha)+(c,)*(a-r-len(beta))+tuple(c-j for j in beta[::-1])
                            assert len(lam)==a and sum(lam)==a*b
                            S=mixed(a,d+q,(-1)**c,alpha,beta)
                            T=mixed(b,d,(-1)**c,alpha,(c,)*q+beta)
                            assert 0<=S<=T,(lam,S,T)
                            if a<=4:
                                assert direct(a,b,lam)==S and direct(b,a,lam)==T
                                directs+=2
                            if S and (a,d,q) in [(7,1,1),(8,0,1),(5,1,2),(5,1,1),(9,3,1)]:
                                print('%d %d %d  %-13s %-6s %5d  %8d'%(a,q,c,alpha,beta,S,T))
                            count+=1
                            positive+=S>0
                            parity+=c%2
                            strict+=T>S
                mixed_weight.cache_clear()
    print('Labels:',count,'positive sources:',positive,'odd bases:',parity,'strict gains:',strict)
    print('Direct unshifted multiplicities checked:',directs)


if __name__=='__main__':
    test()

