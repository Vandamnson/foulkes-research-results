"""Finite character checks of the necessary dimension inequalities in the one-zero restriction argument."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(root / name) for name in ('dual-count', 'omission-count')]
import small, newton
small.low = newton.low
from small import centered, ordinary

counts = Counter()
examples = {}
for a in range(4, 12):
    for s in range(1,4):
        q=a+s
        for g in range(1,s+1):
            b=a+g
            for h in range(2,a):
                for rev in combinations_with_replacement(range(1,h+1),s):
                    D=sum(rev)
                    if h<D+s+g: continue
                    for t in sorted({1,2,a//2,a-1,a}):
                        c=(h,)*t+(rev[-1],)*(a-t)+rev[::-1]
                        tail=tuple(sum(x>=i for x in c) for i in range(1,h+1))
                        if sum(tail)+q>a*(b-1): continue
                        S=ordinary(a,b,tail)
                        Sm=ordinary(a,b-1,tail)
                        T=ordinary(b,a,tail)
                        Tm=ordinary(b-1,a,tail)
                        I=centered(b-1,tail)
                        J=centered(a,tail)
                        assert T-Tm>=I-Tm>=J-Sm>=S-Sm>=0
                        counts["one zero"]+=1
                        counts["gap at least two"]+=g>=2
                        counts["tight height"]+=h==D+s+g
                        counts["positive source increment"]+=S>Sm
                        counts["positive covered unrestricted space"]+=I>0
                        if S>Sm:
                            examples.setdefault((s,g),(a,b,tail,S-Sm,T-Tm))
print(dict(sorted(counts.items())))
for (s,g),x in sorted(examples.items()):
    print("s,g =",s,g," example a,b,tail,increments =",x)
