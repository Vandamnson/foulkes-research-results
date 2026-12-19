"""Independent residual multiplicities via centered characters and capped Weyl counts."""
from pathlib import Path
import sys
from functools import cache
from collections import Counter
from routes import triples, choose, remove, strip

base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"sum-bound"))
sys.path.insert(0,str(base/"polarized-quotient"))
from characters import centered
from mixed import coefficient


def trim(w):
    return tuple(x for x in w if x)


@cache
def uncap(n, rho):
    return centered(n,rho)-centered(n-1,rho)


@cache
def capped(n,c,rho):
    # H^1(P_{n-1,c}) vanishes here, so the adjacent difference gives L.
    assert sum(rho)+rho[0]<=(n-1)*c+1
    return coefficient(n,c,rho)-coefficient(n-1,c,rho)


def test(i,j,mu,full):
    m,w = mu[:2]
    p = m+w-i-j
    delta = i-j
    stats = Counter()
    images = {}
    for x,chi,rho in triples(i,j,mu):
        z=chi[0]-j-x
        B=sum(rho[1:])-sum(chi[2:])
        t,q=choose(i,j,m,w,p,x,z,B,False)
        l=j-t
        kappa=(rho[0]+x+t,)+rho[1:]
        sigma=(kappa[0]+delta,)+kappa[1:]
        gamma=(i+B-q,kappa[0]+q)+chi[2:]
        assert strip(gamma,sigma,j) and strip(mu,gamma,l)
        need=uncap(j-2,trim(rho))
        grow=uncap(j-2,trim(kappa))
        if sigma[0]<=l-1:
            size=uncap(i-2,trim(sigma))
        else:
            # Removing the unique forbidden degree l leaves exactly
            # the lower rows, by horizontal Pieri. See REVIEW.md.
            assert sigma[0]==l and sigma[1]<l
            assert sum(sigma)+sigma[0]<=(i-3)*(l-1)+1
            size=uncap(i-2,trim(sigma))-uncap(i-3,trim(sigma[1:]))
        if full:
            assert size==capped(i-2,l-1,trim(sigma))
        assert size>=grow>=need>=0, (mu,rho,need,grow,size)
        assert (l,sigma,gamma) not in images
        images[l,sigma,gamma]=need
        stats['paths']+=1
        stats['used']+=need
        stats['capacity']+=size
        stats['x positive']+=need if x else 0
        stats['z positive']+=need if z else 0
        stats['width exceeds cap']+=int(sigma[0]>l-1)
    # Independently enumerate the ordinary one-site terms at the
    # selected levels. None can have an output label in images.
    for l in sorted(set(k[0] for k in images)):
        for gamma in remove(mu,l):
            for kappa in remove(gamma,i):
                if kappa[0]>=l:
                    continue
                sigma = (kappa[0]+delta,)+kappa[1:]
                assert strip(gamma,sigma,j)
                assert (l,sigma,gamma) not in images
                if full:
                    src=uncap(j-2,trim(kappa))
                    tgt=capped(i-2,l-1,trim(sigma))
                    assert tgt>=src>=0
                stats['old paths']+=1
    return stats


if __name__=="__main__":
    for i,j,full,p in ((8,7,True,0),(13,12,False,1),(14,13,False,1),(15,14,False,1)):
        stats=Counter()
        for w in ((5,6,7) if full else (8,j-1,j)):
            for ones in range(5):
                mu=(i+j+p-w,w)+(2,)*(j-3-ones)+(1,)*ones
                stats.update(test(i,j,mu,full))
        print((i,j,p),dict(sorted(stats.items())),flush=True)
