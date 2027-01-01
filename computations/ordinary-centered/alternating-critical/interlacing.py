"""Integer checks of the branching filters and the six-quintic contraction."""
from itertools import combinations
from fractions import Fraction

def between(top,row,base):
    return (len(top)==1+len(row)==2+len(base)
            and all(a>=b>=c for a,b,c in zip(top,row,top[1:]))
            and all(a>=b>=c for a,b,c in zip(row,base,row[1:])))

count=0
for P in range(2,42,2):
    outcomes=set()
    for a in range(P+1):
        for h in range(P+2):
            b=a+1-h
            if b<0:continue
            v=(a,-h,-P-1-b)
            good=[(i,-P-1-i) for i in range(-P,a+1)
                  if between(v,(i,-P-1-i),(-P,))]
            if good==[(0,-P-1)]:outcomes.add(v)
    assert outcomes=={(0,0,-P-2),(P,-P-1,-P-1)}
    for z in range(-1,P+1):
        top=(P,z,-P-1,-P-2-z)
        base=(0,-P-1)
        old=(P,-P-1,-P-1)
        new=(P-1,-P,-P-1) if z<P else (P,-P,-P-2)
        assert between(top,old,base) and between(top,new,base)
        assert new!=old and sum(new)==sum(old)
        count+=1
print("alternative middle rows", count)

def sign(a):
    return (-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])
def val(a):
    return 2*sign(a) if len(set(a))==4 and all((i^1) in a for i in a) else 0
pairs=list(combinations(range(6),2))
M=[[Fraction(val(a+b)) for b in pairs] for a in pairs]
det=1
for i in range(15):
    j=next(j for j in range(i,15) if M[j][i])
    if i!=j:
        M[i],M[j]=M[j],M[i]
        det=-det
    det*=M[i][i]
    for j in range(i+1,15):
        t=M[j][i]/M[i][i]
        M[j]=[x-t*y for x,y in zip(M[j],M[i])]
assert abs(det)==2**16
print("six-quintic contraction",len(M),"by",len(M),"absolute determinant",abs(det))
