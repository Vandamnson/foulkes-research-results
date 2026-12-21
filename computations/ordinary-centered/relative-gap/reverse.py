"""Test the two expansions of C_g, including the isolated character."""
from fractions import Fraction
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-lift"))
from column import times_gaussian, centered_add
assert __debug__


def add(acc,poly,i,g,sign):
    r=i-g+1
    if r:
        centered_add(acc,0,times_gaussian(poly,abs(r)-1,1),
                     sign*(-1 if r<0 else 1)*(-1)**(i-g if i>=g else g-i))


def test():
    count=above=below=equal=0
    for f in range(2,18):
        for n in range(2,18):
            top=min(n,f)
            data=[times_gaussian(times_gaussian([1],i,f-i),f,n-i)
                  for i in range(top+1)]
            # Compare every coefficient including signs and both parities.
            for g in range(1,top+1):
                x={}
                for i,p in enumerate(data):
                    add(x,p,i,g,1)
                    if i<top:
                        left=times_gaussian(times_gaussian(data[i+1],i,1),f+n-i-1,1)
                        right=times_gaussian(times_gaussian(p,f-i-1,1),n-i-1,1)
                        assert left==right
                assert x[0]==[(-1)**(g+1)]*(f*n+g-1)
                count+=1
                num=(n-g)*(f-g)
                den=(g+1)*(f+n-g)
                above+=num>den
                equal+=num==den
                below+=num<den
    print("Reversal identities at every weight",count)
    print("Initial ratio above, equal, below one at z=1",above,equal,below)
    assert min(equal,above,below)>0


def boundary(k,shift):
    f,n,g=3*k,4*k,k+shift
    # Start at the last factor rather than summing in the stable direction.
    p=comb(n,f)
    y=0
    for i in range(f,g-1,-1):
        y+=(-1)**(i-g)*(i-g+1)*p
        if i!=g:
            p,r=divmod(p*i*(f+n-i+1),(f-i+1)*(n-i+1))
            assert r==0
    assert p==comb(f,g)*comb(n+f-g,n-g)
    return Fraction(y,p)


if __name__=="__main__":
    test()
    for k in (20,80,320,1280):
        values=[boundary(k,d) for d in (-2,0,2)]
        print("Scale",k,"ratios rounded to eight places",*(f"{float(v):.8f}" for v in values))
        assert all(abs(4*v-1)<12/k for v in values)
