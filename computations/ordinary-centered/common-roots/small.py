"""Small direct weight tables without incidence rings or cycle indices."""
from monomials import grid
from mixed import evaluate
from weights import K, hw

if __name__=='__main__':
    ref=grid(5,5)
    count=mixed=0
    for n in range(3,6):
        for c in range(3,6):
            for q in range(2,4):
                for z in range(1,n-1):
                    for j in range(n-1-z):
                        nu=(q,)*z+(1,)*j
                        tau=(1,)*z if q==3 else ()
                        beta=(2,)*(n-2-z-j)+(1,)*j
                        v=evaluate(n,c,2,tau,beta,True)
                        if q==2: assert v==K(n,c,2,beta)
                        expected={lam[0]:value for lam,value in ref[n,c].items() if lam[1:]==nu}
                        obs={(n*c-sum(nu)-i)//2:x for i,x in hw(v).items()}
                        assert expected==obs,(n,c,nu,expected,obs)
                        count+=1
                        mixed+=int(q==3 and bool(beta))
    print('complete binary characters vs direct monomial enumeration',count)
    print('with both positive additions and deletions',mixed)

