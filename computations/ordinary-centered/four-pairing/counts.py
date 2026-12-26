"""Check all degrees through the correction, list, projection and polarization."""
from itertools import product


def test(s,e,g,y,H,E,z,q,d0):
    j=100+5*d0
    N=z+j
    M=q+j
    a=N+M+s+e+g
    b=a+1
    row=N+3*M+y+2*e+4*g
    mu=row+H-E
    delta=2*a-mu
    core=y+H-E+2*e+4*g
    # Twelve square and three top exterior entries, eight contractions.
    chi=3*2+3-2+d0
    b0=s+e+g+15+2*d0
    m0=core+12*2+3*4-8+4*d0
    assert b0==s+e+g+2*chi+1
    assert m0==y+2*e+4*g+4*chi+H-E
    eps=abs(z-q-2*(q%2))
    w=(z+3*q-eps)//2
    assert w>=0 and 2*w+eps==z+3*q
    assert b0+z+q+2*(j-chi)==b
    assert row==y+2*e+4*g+4*chi+z+3*q+4*(j-chi)
    assert mu-2*w==m0+eps+4*(j-chi)
    return a%2==1 and 0<=delta<=2


if __name__=="__main__":
    total=active=0
    for s,e,g,z,q,d0 in product(range(5),range(7),range(2),range(10),range(10),range(4)):
        active+=test(s,e,g,2*s,2*s,s,z,q,d0)
        total+=1
    assert active
    print("degree checks",total,"odd a and compatible bottom",active)
    # Read each tuple as sites, row, core and W degrees.
    top=(1,4,3,1)
    letter=(1,1,1,0)
    pairing=(2,4,4,0)
    assert tuple(x+2*y-z for x,y,z in zip(top,letter,pairing))==(1,2,1,1)
    print("corrected W entry has degrees 1 2 1 1")
    for v in range(3,1001):
        a=4*v-1
        N,M,j=2*v-5,2*v-3,v-3
        assert N+M+7==a and 2*M+9-4==a
        assert (N+M-j+3,M+3,M+3,j+3)==(3*v-2,2*v,2*v,v)
    print("family exterior products through v=1000")
