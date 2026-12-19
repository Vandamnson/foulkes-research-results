"""Small boundary cases. Exact symmetric and exterior recursions in the mixed model."""
from pathlib import Path
import sys
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"mixed-center"))
from mixed import mixed,direct


def parts(m,k,limit):
    if m==0:
        yield ()
    elif k:
        for i in range(min(m,limit),(m-1)//k,-1):
            for rest in parts(m-i,k-1,i):
                yield (i,)+rest


def check(b,all_lengths=False):
    count=positive=strict=equal=verified=0
    a=b-1
    for m in range(b+1):
        length=a-1 if (all_lengths or b%2) else min(a-1,m//2)
        for alpha in parts(m,length,m):
            S=mixed(a,0,(-1)**b,(m,),alpha)
            T=mixed(b,1,(-1)**b,(b,m),alpha)
            assert T>=S>=0,(b,m,alpha,S,T)
            if b%2:
                possible={(1,)*(a-1),(3,)+(1,)*(a-3),(3,)+(1,)*(a-2),(4,)+(1,)*(a-3)}
                if a>=5:
                    possible.add((4,2)+(1,)*(a-5))
                assert S==int(alpha in possible),(b,m,alpha,S)
            if b<=6:
                lam=tuple(b+x for x in alpha)+(b,)*(a-1-len(alpha))+(b-m,)
                assert (direct(a,b,lam),direct(b,a,lam))==(S,T)
                verified+=1
            count+=1
            positive+=int(S>0)
            equal+=int(S==T>0)
            strict+=int(T>S)
    print("b",b,"labels",count,"positive source",positive,"strict",strict,
          "positive ties",equal,"direct comparisons",verified,flush=True)


def odd_bases():
    for b,e,f,theta,expected in (
            (5,2,0,(),1),(5,1,1,(2,),1),(5,0,0,(2,),2),
            (5,0,1,(3,),1),(7,0,2,(3,1),5)):
        tail=(1,)*f
        S=mixed(b-1,1,1,(b+1-e,)+tail,theta)
        T=mixed(b,2,1,(b+1,b+1-e)+tail,theta)
        alpha=tuple(t+1 for t in theta)+(1,)*(b-2-f-len(theta))
        assert sum(alpha)==b-e
        assert (S,T)==(1,expected)
        assert S==mixed(b-1,0,-1,(b-e,),alpha)
        assert T==mixed(b,1,-1,(b,b-e),alpha)
        lam=tuple(b+x for x in alpha)+(b,)*f+((e,) if e else ())
        assert direct(b-1,b,lam)==S and direct(b,b-1,lam)==T
        print("odd seed",b,e,f,theta,"source",S,"target",T,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit('Turn on Python assertions')
    odd_bases()
    for b in (4,5,6,7,8):
        check(b,b<=6)
