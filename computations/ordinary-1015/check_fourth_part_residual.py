"""Cross-check the closed residual character against ordinary ternary multiplicities."""
from collections import Counter
from check_third_part_three import gaussian,multiplicity
from check_fourth_part_adjacent import weights


def data(a,b):
    d=b-a

    def series(k):
        if k<0:
            return 0
        return k//2+1-max(0,(k-d)//2+1)

    result={}
    for h in range(a+b+1):
        y=d+1-h
        value=(series(y+a-5)-series(y-6)-int(h<=d-2)
               -(series(y)-series(y-1))-int(h==1))
        if value:
            result[2*h]=value
    return result

def U(k):
    return Counter({j:1 for j in range(k,-k-1,-2)})
def C(n,k):
    return Counter({k*(n-k)-2*i:x for i,x in enumerate(gaussian(n,k))})
def product(a,b):
    ret=Counter()
    for i,x in a.items():
        for j,y in b.items():
            ret[i+j]+=x*y
    return ret
def check(a,d):
    b=a+d; n=a-2; z=2*n+d; H=C(z,n)
    core=product(U(z-1),H)
    core.subtract(C(z,n+1));core.subtract(C(z,n-1))
    out=product(U(d-1),core)
    E=Counter()
    for k,m in data(a,b).items():
        E.update({i:m*v for i,v in U(k).items()})
    out.update(product(E,H))
    cap=(a*b-4)//2
    left=weights(a,b,cap+1);right=weights(b,a,cap+1)
    for r in range(4,cap+1):
        shape=(a*b-4-r,r,4); j=a*b-4-2*r
        val=multiplicity(right,shape)-multiplicity(left,shape)
        assert val==out[j]-out[j+2],(a,b,r,val,out[j]-out[j+2])
    return cap-3

print(sum(check(a,d) for a in range(5,12) for d in range(2,11)),'independent ordinary multiplicities agree')
