"""Direct three-letter plethysms for the two small families."""
from monomials import grid

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    F=grid(9,3)
    print("a b second third source target")
    for a in range(3,8):
        for b in range(a+1,a+3):
            for z in (a+1,a+2):
                rho=(a+2,z)
                if sum(rho)+rho[0]>a*b:
                    continue
                s,t=F[a,b][rho],F[b,a][rho]
                assert s<=t
                print(a,b,*rho,s,t)

