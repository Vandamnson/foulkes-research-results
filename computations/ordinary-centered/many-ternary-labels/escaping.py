"""Test the decreasing-offset selection and donor argument.
The square-sum change is bounded above for arbitrary bounded noncenters.
"""
from itertools import product
from collections import Counter

count=Counter()
L=12
for tau in (-15,-9,-6,-5,-4):
    for s in range(tau,9):
        for p in range(7):
            if s<0 and p<2:
                continue
            if s<0:
                row,h,z,n=1,p+1,-s-1,0
            elif p:
                row,h,z,n=2,p+2,0,s+2
            else:
                row,h,z,n=3,3,0,s+3
            j=s-tau-n
            assert j>=0 and tau-p+j+z==-h
            assert row==1 or j>=1
            assert -1-s-z+n+p==h-1
            D=30
            # A sufficient threshold for losing more than any possible
            # gain at a bounded receiver and at missed marks.
            large=1+(h*h+(L+p+1)*(2*L+1))//2+L
            deg=[D]*(D-1-s-z)+[D+1]*n+[D+large]*p
            assert len(deg)==D+h-1
            assert all(x>i for i,x in enumerate(deg[:D+1]))
            assert all(x>i for i,x in enumerate(deg) if row!=3 or i+1<len(deg))
            if row==3:
                assert deg[-1]==len(deg)-1
                assert n-1+2<=s-tau
            for w in ('u','repeated','single','blank','external','center'):
                if (w=='center' and p==0) or (w=='blank' and z==0):
                    continue
                # At u, a repeated receiver or a center, the repeated
                # count is unchanged apart from missed singleton marks.
                for gamma in range(j+1):
                    tn=tau+gamma+(w not in ('u','repeated','center'))
                    assert tn>=tau
                    if tn==tau:
                        assert gamma==0 and w in ('u','repeated','center')
                    else:
                        count[row,'tau exclusion']+=1
                if w not in ('u','repeated','center'):
                    continue
                for eta,y in product(range(z+1),range(n+1)):
                    sn=s+eta-y
                    if s<0:
                        assert s<=sn<=-1
                    else:
                        assert sn<=s
                    if sn!=s:
                        count[row,'support exclusion']+=1
                    else:
                        assert eta==y==0
                if w=='center':
                    # At most L original high positions in this finite
                    # representative. A receiver this large forces many twos up.
                    assert large-h-L>L
                    count[row,'center exclusion']+=1
                    continue
                for pc,eps in product(range(p+1),range(1+(w!='u'))):
                    for d in ((h,) if w=='u' else range(2,L+1)):
                        m=d-h+eps+pc
                        if m<0:
                            continue
                        upper=m*(2*L+1)+(h-eps)**2-d**2-pc*(2*large-1)
                        if pc:
                            assert upper<0
                            count[row,'square exclusion']+=1
                        else:
                            assert m<d and (w!='u' or m==0)
                            count[row,'remaining']+=1
for key,v in sorted(count.items()):
    print('row',*key,v)
print('The square-sum threshold and ending donor comparisons passed.')
