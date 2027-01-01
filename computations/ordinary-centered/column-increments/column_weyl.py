"""Direct four-corner Weyl differences on all small two-column tails."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'hook-increments'))
from hook_mixed import ordinary


@cache
def diff(a,b,mu):
    if a<=0 or b<=0 or a*b<mu[0]+sum(mu):
        return 0
    t=ordinary(b,a,mu)
    s=ordinary(a,b,mu)
    assert t>=s>=0,(a,b,mu,s,t)
    return t-s


def checks(n):
    counts=Counter()
    for b in range(3,n+1):
        for a in range(2,b):
            for m in range(1,b-1):
                for l in range(1,m+1):
                    for B in range(2,(a*b-m-l)//2+1):
                        mu=(B,)+(2,)*l+(1,)*(m-l)
                        z=a*b-m-l-2*B
                        v=diff(a,b,mu)
                        x=diff(a,b-1,mu)
                        y=diff(a-1,b,mu)
                        u=diff(a-1,b-1,mu)
                        assert v-x>=y-u>=0,(a,b,mu,v,x,y,u)
                        counts["labels"]+=1
                        counts["one two" if l==1 else "multiple twos"]+=1
                        counts["four legal" if z>=a+b-1 else
                               "three legal" if z>=b else
                               "two legal" if z>=a else "one legal"]+=1
                        if v-x>y-u: counts["strict"]+=1
        print("through b =",b,dict(sorted(counts.items())),flush=True)


if __name__=="__main__":
    checks(7)
