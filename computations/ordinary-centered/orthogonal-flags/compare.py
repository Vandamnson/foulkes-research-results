"""Compare angular kernels, spin counts and direct finite character calculations."""
from pathlib import Path
import sys
from rotation import constraints
base = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/"binary-strings"))
from strings import top_strings, predicted
from orbits import test, partitions
from mixed import direct
assert __debug__


def regular():
    done = 0
    for n,d in ((3,2),(3,4),(4,2),(4,4),(5,2)):
        total = 0
        heights = set()
        for lam in partitions(n*d,n):
            padded = lam+(0,)*(n-len(lam))
            c = d+2
            gamma = tuple(c-i for i in reversed(padded) if i<c)
            theta = tuple(i-c for i in padded if i>c)
            if sum(theta)>2 or len(gamma)>5:
                continue
            t = constraints(gamma,theta)[-1]
            assert t == direct(n,d,lam),(n,d,lam,gamma,theta,t)
            heights.add(len(gamma))
            total += 1
        done += total
        print("outer",n,"inner",d,"direct comparisons",total,"heights",sorted(heights))
    print("direct total",done)


def adjacent():
    total = dropped = loss = large = 0
    for b in (5,7,9):
        for h in (0,1,2,3):
            for sigma in partitions(h,2):
                for e in range(h+3):
                    v = h+2-e
                    if v>3:
                        continue
                    for theta in partitions(v,2):
                        if len(sigma)+len(theta)>b-2:
                            continue
                        g = (b+1,b+1-e)+(sigma or (0,))
                        data = test(b,sigma,theta,b<=5)
                        if data is None:
                            continue
                        S,T,A,B = data
                        L = 2*(h+v)-b-1
                        F = predicted(e,top_strings(sigma[1:],theta,L)) if L>=0 else 0
                        all_caps = constraints(g,theta)
                        relaxed = constraints(g,theta,last=len(g)>3,drop=2)
                        assert all_caps[-2:]==[B,T]
                        assert relaxed[-2]-relaxed[-1]==F,(g,theta,F,relaxed)
                        assert F>=B-T>=0
                        assert relaxed[-2]>=B and relaxed[-1]>=T
                        large += e>2
                        total += 1
                        dropped += F>B-T
                        loss += B>T
    print("adjacent",total,"including larger e",large,"nonzero losses",loss,"strict rank drops",dropped)


if __name__ == "__main__":
    regular()
    adjacent()
