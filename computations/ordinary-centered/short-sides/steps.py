"""Compare the ordinary cycle trace with signed fixed-site sums for every step."""
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-sites"))
from fixed import reference,coefficients,profile
assert __debug__


def main():
    counts=Counter()
    example=None
    for a,b in ((5,6),(5,7),(6,7),(6,8),(7,8)):
        old=counts["steps"]
        for g in ((2,2),(3,2),(3,3),(2,2,2),(3,3,2),(3,3,3),(4,3,2)):
            if len(g)+2>a:
                continue
            for B in range(g[0],(a*(b-1)-sum(g))//2+1):
                def lam(n,d):
                    A=n*d-B-sum(g)
                    assert A>=B
                    return (A,B)+g
                def value(n,d,gain=False):
                    t=lam(n,d)
                    s,f=coefficients(t,n,d,0,1,gain)
                    v=reference(t,n,d)
                    if gain:
                        v-=reference(lam(n-1,d),n-1,d)
                    assert s==v
                    counts["trace comparisons"]+=1
                    counts["signed profile"]+=int(min(f)<0)
                    return v
                values=[]
                for N in range(a+1,b+1):
                    d=a+b-N
                    S=value(N-1,d+1)
                    R=value(N-1,d)
                    T=value(N,d)
                    G=value(N,d,True)
                    L=S-R
                    assert G==T-R>=0 and G-L==T-S
                    values.append(T-S)
                    counts["steps"]+=1
                    counts["positive G"]+=G>0
                    counts["G positive and smaller than L"]+=0<G<L
                    counts["step decrease"]+=T<S
                    if T<S and example is None:
                        example=(a,b,lam(a,b),N,d,S,R,T,G,L,reference(lam(a,b),a,b),reference(lam(b,a),b,a))
                assert sum(values)==reference(lam(b,a),b,a)-reference(lam(a,b),a,b)>=0
                counts["ordinary comparisons"]+=1
                counts["strict ordinary comparisons"]+=sum(values)>0
        print("a b",a,b,"steps",counts["steps"]-old)
        profile.cache_clear()
    for key in sorted(counts):
        print(key,counts[key])
    print("finite decrease a b input N d S R T G L initial final",example)


if __name__=="__main__":
    main()
