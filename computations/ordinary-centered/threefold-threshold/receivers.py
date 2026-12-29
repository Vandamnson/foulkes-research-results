"""Check the receiver bounds by direct threshold changes. Scores in hundredths."""
from collections import Counter
from itertools import product


def run():
    B = 12
    def V(s):
        return -56*max(s+1,0)+110*min(s+3,0)

    def U(t):
        return -40*max(t+1,0)+110*min(t+B,0)

    counts = Counter()
    for t in (-19,-14,-13,-12,-11,-10,-5,-3,-2,-1,0,1,3,23):
        for s in sorted({t,t+1,t+4,-6,-4,-3,-2,-1,0,1,2,4,26}):
            if s < t:
                continue
            for p in (0,1,3):
                if t>=-B+2:
                    row = 'A'
                    h,q,z = p+3,max(2,t+3),max(-s-1,0)
                    j = max(-t-1,0)-z
                elif s>=0:
                    if p==0 and s<=1:
                        continue
                    row,h,q,z,j = 'B',p+3,0,0,-t-3
                elif p==0:
                    continue
                elif s>=-2:
                    row,h,q,z,j = 'C',p+2,0,-s-1,s-t-1
                else:
                    row,h,q,z,j = 'D',p+2,0,-s-2,s-t
                l = s-t-j
                # (receiver class, old degree, exponent at u, already marked).
                # Large repeated receiver degree for testing the unadjusted
                # lower bound only. Centers are excluded using selection.py.
                kinds = [('target',0,h,0)]
                kinds.extend(('main',d,a,1) for d,a in product((2,3,5,10),(0,1)))
                for name,d,mark,size in [('zero',0,0,1),('zmark',0,1,z),
                                          ('one',1,0,l),('omark',1,1,j),('two',2,0,q)]:
                    if size:
                        kinds.extend((name,d,a,mark) for a in (0,1))
                for name,d,a,marked in kinds:
                    other = name not in ('target','main')
                    target = name=='target'
                    du = 0 if target else h-a
                    base = (du>=3)-(d>=3)
                    ranges = (range(q+1-(name=='two')),range(l+1-(name=='one')),
                              range(j+1-(name=='omark')), range(z+1-(name=='zmark')))
                    for x,y,g,n in product(*ranges):
                        # Recompute N1,N2 changes at w,u and at the four kinds
                        # of changed low positions, independently of (4)-(5).
                        ds = (du>=1)-(d>=1)+n-y
                        dt = (du>=2)-(d>=2)+g-x
                        v,u = V(s+ds)-V(s), U(t+dt)-U(t)
                        assert v>=(-56 if other else 0)
                        assert u>=(-40 if other else 0)
                        gain0 = 100*base+u+v
                        assert gain0>=40*(x+y)-400
                        counts['threshold comparisons']+=1
                        if gain0>0:
                            continue
                        for c in range(p+1):
                            # Changed exponent sum: mark misses balance
                            # the full receiver, the remaining positives and u.
                            m = d+x+y+c+a-h-g-n
                            if m<0:
                                continue
                            for m2 in range(min(m,2)+1):
                                gain = gain0+100*m2
                                if gain>0 or (gain==0 and c):
                                    continue
                                assert x+y<20
                                assert m2<=1
                                if t<-B:
                                    assert not other and g==0
                                if s<-3 and row=='D':
                                    assert n==0
                                if not other and base==0:
                                    assert m2==0 and c==0
                                    assert x==0 or q==2
                                    assert y==0 or row=='C'
                                    if not target and m>=d:
                                        assert m==d==2 and a==1 and h==3
                                        counts['quadratic endpoint']+=1
                                elif not other:
                                    assert d>=3 and h==3 and a==1
                                    if m2:
                                        assert c==0 and m<=d
                                        assert x==0 or q==2
                                        assert y==0 or row=='C'
                                        if m==d:
                                            counts['single protected endpoint']+=1
                                    else:
                                        assert c+(y if row!='C' else 0)<=1
                                else:
                                    assert h==3 and a==1 and m2==0
                                    if row in 'AB':
                                        assert y<=(d==0) and p==0
                                    else:
                                        assert p==1 and x==0
                                    assert c+(y+(name=='one') if row!='C' else 0)<=1
                                counts['remaining '+row]+=1
    for name in ['quadratic endpoint','single protected endpoint']+['remaining '+r for r in 'ABCD']:
        assert counts[name]>0
    for name in sorted(counts):
        print(name,counts[name])


if __name__=='__main__':
    run()
