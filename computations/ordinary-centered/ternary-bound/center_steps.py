"""Check donor counts and strictness independently of the polynomial lifts."""
from collections import Counter

tally=Counter()
for D in (40,100):
    for p in range(8):
        for s in range(2 if not p else -18,24):
            for t in range(-20,s+1):
                n=s-t
                z=0
                reason='strict'
                if p and s<=-3:
                    z=-s-2
                    ones=twos=0
                    h=p+2
                    reason='zero'
                elif p and s<0:
                    z=-s-1
                    ones=int(n!=0)
                    twos=1-ones
                    h=p+2
                elif p and s==0 and t<=-4:
                    h=p+2
                    ones,twos=2,0
                else:
                    h=p+3
                    twos=0 if t<=-4 else max(1,t+3)
                    ones=s+3-twos
                    if not twos:
                        reason='singleton'
                assert 0<=ones<=n
                zeros=D-1-s
                donors=[D]*(zeros-z)+[D+1]*ones+[D+2]*twos
                centers=[D+h+i for i in range(p)]
                assert len(donors)+len(centers)==D+h-1
                equality=[]
                for i,b in enumerate(donors+centers):
                    assert b>=i
                    if b==i:
                        equality.append(i)
                if reason=='strict':
                    assert not equality
                else:
                    assert equality==[len(donors)-1]
                    if reason=='zero':
                        assert zeros>=D+2 and z>=1
                    else:
                        assert s>=1 and n>=max(5,ones+1)
                        # Merging a singleton to an old position:
                        # s falls, the U correction cannot fall.
                        for tn in (t,t+1):
                            assert tn<=-3
                            assert min(tn+4,0)>=min(t+4,0)
                tally[reason]+=1

for n,count in sorted(tally.items()):
    print(n,count)
# Uniform square-sum dominance on representative bounded configurations.
for cap in range(3,31):
    for p in range(1,11):
        h=p+3
        d=20*(p+cap+5)**2
        # With a bounded receiver no more than p+cap+3 misses matter.
        assert 2*d-1>(2*cap+1)*(p+cap+3)+h*h
        # When a center receives it loses its full square.
        assert d*d>(2*cap+1)*(d+p+3)+h*h
print('All final donor and square-sum tests passed.')
