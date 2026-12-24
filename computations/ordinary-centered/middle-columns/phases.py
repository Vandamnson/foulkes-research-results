"""Test scalar progressions, columns, and both auxiliary angles modulo q."""
from collections import Counter
from itertools import product
from math import cos,pi
assert __debug__


def main():
    cnt=Counter()
    for q in (2,3,4,5,6,7):
        dist=[1-cos(2*pi*j/q) for j in range(q)]
        for x,b,z,u,v,p,r in product(range(q),repeat=7):
            if not (x or b or z or u or v or p or r):
                continue
            w=z+u
            for high in (False,True):
                if high:
                    # I0={1}, toggles leave the low levels, one mark at a time.
                    start=(w+8*x,w+b+5*x,w-u+4*x,w+v+4*x,w+p,w+r)
                else:
                    # I={1}, one positive later exponent, both mark modes.
                    h=w+3*b+2*p+3*r+2*x
                    start=(h,h+b,h-u,h+v,h+p,h+r)
                loss=[sum(dist[(a+j*x)%q] for j in (0,1,2))/3 for a in start]
                visible=[any((a+j*x)%q for j in (0,1,2)) for a in start]
                assert any(visible)
                assert visible==[a>0 for a in loss]
                cnt["high" if high else "low"]+=1
                if not any(visible[:4]):
                    cnt["invisible without mark changes"]+=1
                if not any(visible[0:2]+visible[4:]):
                    cnt["invisible without bit changes"]+=1
                if not high:
                    for j,a in enumerate((b,-u,v,p,r),1):
                        assert dist[a%q]<=2*(loss[0]+loss[j])+1e-10
                        cnt["chord inequalities"]+=1
    for k,v in cnt.items():
        assert v>0
        print(k,v)


if __name__=="__main__":
    main()
