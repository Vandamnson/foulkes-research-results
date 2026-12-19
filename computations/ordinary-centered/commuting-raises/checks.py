"""Cross-check the two linear tests, their spin counts, and seed dimensions."""
from pathlib import Path
from collections import Counter
import sys
from linear import pair
base = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/"rank-one-ground"))
from first_order import source
from residual import spaces
sys.path.insert(0,str(base/"binary-strings"))
from strings import top_strings
from orbits import partitions,mixed,direct
assert __debug__


def spin(beta,theta,m,e):
    cost = sum(beta)+3*sum(theta)-m
    return sum(top_strings(beta,theta,cost)[-e-1:]) if cost>=0 else 0


def check():
    data = Counter()
    for c in (6,8,10):
        for h in range(5):
            for s in partitions(h,3):
                for e in range(4):
                    v = h+2-e
                    if v<0 or v>4: continue
                    for t in partitions(v,2):
                        if len(s+t)>c-3 or max(s,default=0)>c-e: continue
                        if sum(s[1:])+v>5 or (v==4 and len(t)>1 and len(s)>1):
                            continue
                        a,b,z = pair(c,s,t,True)
                        k = source(s,t,c)
                        k2 = spaces(s,t,c)[2]
                        m = c-e-max(s,default=0)
                        assert a[-1]+b[-1]==k and z[-1]==k2,(c,s,t,a,b,z,k,k2)
                        assert z[-2]==spin(s[1:],t,m,e),(c,s,t,z)
                        beta2 = (max(s,default=0)+1,)+s[2:]
                        q = max(s,default=0)+1-max(s[1:],default=0)
                        assert z[-2]-z[-1]<=spin(beta2,t,m+q,e)
                        if m>=2 and len(s+t)<=c-5:
                            for d,val in ((1,k),(2,k2)):
                                def coeff(b):
                                    return mixed(b+d-3,d,1,(b,)*(d-1)+(b-e,)+s,t)
                                assert coeff(c)-coeff(c-2)==val
                            data['width differences'] += 1
                        data["pairs"] += 1
                        data["at least two deficit rows"] += len(s)>1
                        data["at least three deficit rows"] += len(s)>2
                        data["two excess rows"] += len(t)==2
                        data["source restricted by L"] += a[-2]+b[-2]>k
                        data["target restricted by L"] += z[-2]>k2
                        data["tie"] += m==0
    print(dict(data))


def seeds():
    for n,d,lam,g,t,value in [
        (4,4,(16,),(6,6,6),(10,),1),
        (5,4,(9,6,2,2,1),(5,4,4),(3,),1)]:
        assert direct(n,d,lam)==mixed(n,2,1,g,t)==value
        print("seed",n,d,lam,"deficits",g,"excess",t,"multiplicity",value)
    for c in range(6,19,2):
        s,t = (3,),(5,)
        a,b,z = pair(c,s,t,True)
        assert a[-1]+b[-1]==source(s,t,c) and z[-1]==spaces(s,t,c)[2]
        assert z[-2]==spin((),t,c-3,0)
        print(c,"source split",a[-1],b[-1],"target steps",z,"second space",spin((4,),t,c+1,0))


if __name__=="__main__":
    seeds()
    check()
