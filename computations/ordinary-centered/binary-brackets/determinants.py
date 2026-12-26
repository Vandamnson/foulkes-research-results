"""Check the binary contraction on its leading slice and the quintic example."""
from math import factorial, comb, perm
from collections import defaultdict
from fractions import Fraction
assert __debug__


def pair(n,a,b):
    # Coefficients indexed by the exponent of the second variable.
    return sum(Fraction((-1)**i*a.get(i,0)*b.get(n-i,0),comb(n,i)) for i in range(n+1))


def form(n,r):
    return {2*j:(-1)**j*comb((n-r)//2,j) for j in range((n-r)//2+1)}


def fourth(f):
    out=defaultdict(int)
    for i,fi in f.items():
        for j,fj in f.items():
            for l in range(5):
                val=((-1)**l*comb(4,l)*perm(5-i,4-l)*perm(i,l)
                    *perm(5-j,l)*perm(j,4-l))
                if val: out[i+j-4]+=fi*fj*val
    return dict(out)


def tests():
    count=0
    for n in range(2,66,2):
        for r in range(0,n+1,2):
            for s in range(0,n+1,2):
                val=pair(n,form(n,r),form(n,s))*(-1)**(n//2)
                assert (val>0 if r+s<=n else val==0)
                count+=1
    print(count,"binary contractions")
    f={2:1,3:1}  # x^2 y^2 (x+y)
    quad=fourth(f)
    disc=quad[1]**2-4*quad[0]*quad[2]
    assert disc
    print("Fourth transvectant of x^2 y^2 (x+y), y degrees 0 through 2",
          tuple(quad[i] for i in range(3)),"discriminant",disc)
    assert pair(10,{5:1},{2:1,5:2,8:1})==Fraction(-1,126)
    print("Pairing of (xy)^5 and (xy)^2 (x^3+y^3)^2",-1,"/",126)
    for j in range(1,101):
        g=8*j
        b=5*g+11
        assert 2*(2*g+2)<=b-2 and 3*g+2+2==3*g+4
        assert (g+2)+4*g+4+5==b
        assert 4*g+6<=b<6*g+7
    print("100 parameter checks for the family")


if __name__=="__main__":
    tests()
