"""Site counts, twists, dimensions and copy costs in the two comparisons."""
from itertools import product
from math import comb


def check(s,e,f,y,H,E,z,alpha,beta,c):
    # e,f count old size-one and size-three exterior generators.
    assert y+H-E>=s
    row=y+e+3*f
    b0=s+e+f+8+2*alpha+beta
    chi=6-2+alpha+beta
    m0=row+4*chi+H-E
    assert m0==(y+H-E)+e+3*f+24+4*alpha+4*beta-8
    j=5*b0
    N=2*j+z
    a=N+c+s+e+f
    b=a+1
    gamma=2*N+4*c+row
    J=j+c-chi
    jnew=J//2
    cnew=J-jnew
    empty=b-b0-z-2*jnew-cnew
    assert min(jnew,cnew,empty)>0
    assert 4*(chi+jnew+cnew)+2*z+row==gamma
    mu=gamma+H-E
    eps=z%2
    w=z-eps
    assert m0+2*z+4*(jnew+cnew)==mu
    assert m0+2*eps+4*(jnew+cnew)==mu-2*w
    return 2*a-mu


def general(k,h):
    assert 4*comb(k,h+1)>2*k
    assert min(comb(k,h+1),comb(k,h-1))>=k
    assert comb(k,h)>=2 and min(comb(k-1,h),comb(k-1,h-1))>=k-1
    diff=comb(k,h-2)+2*comb(k,h)+4*comb(k,h+2)
    assert diff>k*k+4+k
    sizes=range(h-2,k+1,2)
    gain=sum(comb(k,i)*(i-h+3-(i>=h)) for i in sizes)-len(sizes)-k*k-4
    assert gain>0
    return gain


if __name__=="__main__":
    total=valid=0
    for s,e,f,H,z,c in product(range(4),range(5),range(5),range(3),range(7),range(4)):
        delta=check(s,e,f,2*s,s+H,H,z,s+1,H+2,c)
        total+=1
        valid+=0<=delta<=2
    assert valid
    print("degree identities",total,"with last part in [0,2]",valid)
    for q,pivots in ((4,1),(5,2),(3,2),(2,1),(4,1)):
        assert q+1-pivots>=1
    print("four-position maximum source loss 3, target gain",6+5-4-1)
    count=0
    for k in range(6,101):
        gains=[general(k,h) for h in range(2,k-1)]
        if k in (6,7,8,10,30,100):
            print("k",k,"least general gain",min(gains))
        count+=len(gains)
    print("checked size pairs",count)
