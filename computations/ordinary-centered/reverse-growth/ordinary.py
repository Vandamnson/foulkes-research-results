"""Low-degree tests against the ordinary coefficients, including deficient ranks."""
from collections import Counter
from slice import parts,dim,mixed
from mixed import mixed_weight,direct
assert __debug__


def tests():
    for j,d in ((1,2),(1,3),(2,3)):
        counts=Counter()
        example=None
        for c in (6,8,10,12):
            a,b=c-d,c-j
            for h in range(3 if d==2 else 1):
                theta=(h,) if h else ()
                for m in range(min(3,h+j*d)+1):
                    for alpha in parts(m,2):
                        if j+len(alpha+theta)>a: continue
                        for delta in parts(j*d+h-m,j):
                            pad=delta+(0,)*(j-len(delta))
                            beta=tuple(c-i for i in reversed(pad))+theta
                            if min(beta)<1 or tuple(sorted(beta,reverse=True))!=beta: continue
                            S=mixed(a,j,1,beta,alpha)
                            T=mixed(b,d,1,(c,)*(d-j)+beta,alpha)
                            Ds,Dt=(dim(r,theta,alpha,delta) for r in (j,d))
                            assert 0<=S<=Ds<=Dt and S<=T
                            if a<=4:
                                lam=tuple(c+i for i in alpha)+(c,)*(a-len(alpha+beta))+tuple(c-i for i in reversed(beta))
                                assert sum(lam)==a*b
                                assert S==direct(a,b,lam) and T==direct(b,a,lam)
                                counts['direct pairs']+=1
                            counts['pairs']+=1
                            counts['positive']+=int(S>0)
                            counts['S=Ds']+=int(S==Ds)
                            counts['T<Dt']+=int(T<Dt)
                            if S and Dt>T and example is None:
                                example=(c,theta,alpha,delta,(S,Ds,Dt,T))
        print('j,d:',(j,d),sorted(counts.items()))
        if example: print('Small c,theta,alpha,delta,(S,Ds,Dt,T):',example)
        mixed_weight.cache_clear()


if __name__=='__main__':
    tests()
