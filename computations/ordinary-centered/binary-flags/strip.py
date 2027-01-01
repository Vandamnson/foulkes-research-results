"""First-gap strip of Second.md, Section 3, checked by direct Weyl arithmetic."""
from formula import *
if __name__=='__main__':
    counts=Counter()
    for a,b in [(5,6),(5,7),(5,8),(5,9),(5,10),(5,11),(6,8),(6,10),(7,8),(7,10)]:
        for m in range(2*a-3,3*a-7):
            r=3*a-8-m
            for p in range(b-1):
                if (a*b-m-p)%2:continue
                B=(a*b-m-p)//2
                if B-4-r<p:continue
                lam=(B+m,B,p)
                pred=(B+m-a+2,B-2,p)
                gamma=(B-4,B-4-r,p)
                x=B-3*b
                Y=(p,)
                rect=[P(a,b-3,gamma,T) for T in (False,True)]
                pre=[F(a,b-1,pred,T,2)-rect[T] for T in (False,True)]
                end=[F(a,b,lam,T,2) for T in (False,True)]
                corrected=[F(a,b,lam,T,3)+rect[T] for T in (False,True)]
                assert corrected==[v-u for u,v in zip(pre,end)]
                assert min(pre+corrected)>=0
                counts['strip']+=1
                counts['nonzero kernel in at least one orientation']+=int(any(rect))
                counts['negative uncorrected G3']+=int(corrected[1]-rect[1]<corrected[0]-rect[0])
                if b>=x+omega(3,Y):
                    S=coeff(source(a,3,0,Y,max(0,x)),x,Y)
                    T=coeff(target(a,3,Y,max(0,x)),x,Y)
                    assert [S,T]==corrected and S<=T,(a,b,lam,corrected,S,T)
                    counts['stable corrected']+=1
                if B+p<3*b-3:assert corrected[0]==0
        for z in (P,F,pleth,source,target,center):z.cache_clear()
    print(dict(counts))
