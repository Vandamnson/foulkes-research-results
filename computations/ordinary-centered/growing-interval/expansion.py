"""Exact column coefficients at three to five columns versus cycle traces."""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"leading-interval"))
from leading import correction, formula, sites, reference

assert __debug__


def main():
    stats=Counter()
    shapes=set()
    for n,f,t in ((4,5,3),(4,6,3),(5,5,3),(5,6,3),(5,6,4),(6,6,4)):
        prev=stats["equal"]
        for m in range(3,6 if n==4 else 5):
            for c in range(2):
                for more in (0,1):
                    q=c+m+more
                    for end in ((),(c+1,),(q,))[:1+2*(n>t+1)]:
                        if n==6 and (more or end==(q,) or m==4 and end):
                            continue
                        for offset in (0,1,2):
                            tail=(q+offset,)+(q,)*(t-2)+(q,)+end
                            lam=(n*f-sum(tail),)+tail
                            if lam[0]<lam[1]:
                                continue
                            want=reference(lam,n,f)
                            got=formula(lam,n,f,c,t,m)
                            assert got==want,(lam,n,f,c,t,m,got,want)
                            shapes.add((n,f,lam))
                            stats["equal"]+=1
                            stats["nonzero"]+=got>0
                            stats["both signs of deviation"]+=more and c and len(lam)<n
                            stats["odd base"]+=c
                            stats["columns "+str(m)]+=1
                            stats["tied scalar and column targets"]+=t==4
                            if t==4:
                                stats["omitting scalar root changes result"]+=(
                                    got!=formula(lam,n,f,c,t,m,"no-ties"))
        print("n f t",n,f,t,"exact matches",stats["equal"]-prev)
        sites.cache_clear()
        correction.cache_clear()
    assert min(stats.values())>0
    print("distinct ordinary coefficients",len(shapes))
    for key,val in sorted(stats.items()):
        print(key,val)


if __name__=="__main__":
    main()
