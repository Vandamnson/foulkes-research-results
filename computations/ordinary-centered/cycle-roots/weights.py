"""Check the angular recovery in w0 coordinates and weighted weak directions."""
from collections import Counter
from itertools import product
from math import cos,pi
assert __debug__


def check():
    count=Counter()
    for q in (2,3,4,5):
        v=[1-cos(2*pi*j/q) for j in range(q)]
        v[0]=0.
        def cost(i):
            return v[i%q]
        for x,b,s,w,u,y,p,r in product(range(q),repeat=8):
            # x = unscaled second angle, b strong scalar, s weak scalar,
            # w = original count, u a positive weak bit, y negative strong bit.
            w0=(w+u)%q
            assert (w0-u)%q==w
            if not any((x,b,s,w,u,y,p,r)):
                continue
            for high in (True,False):
                if high:
                    start=[w0+8*x,w0+4*x+b,w0+s,w0-u+5*x,w0+y+5*x,w0+p,w0+r]
                else:
                    # Fixed weak choices, a strong bit opposite its maximum,
                    # a third unit and two mark modes. Alter one coordinate at a time.
                    h=w0+y+3*b+2*p+r+2*x
                    start=[h,h+b,h+s,h-u,h-y,h+p,h+r]
                hit=[any((a+i*x)%q for i in range(3)) for a in start]
                assert any(hit)
                count["large" if high else "small"]+=1
                if not any(hit[:2]+hit[4:]):
                    assert not any((x,b,w0,y,p,r))
                    count["visible only through weak changes"]+=1
                if not any(hit[:5]):
                    assert not any((x,b,y,s,u))
                    assert (w0 if high else w0+2*p+r)%q==0
                    count['count offset by mark modes']+=bool(w0)
                    count["visible only through mark changes"]+=1
                # Chord costs. The weak factor may differ by many orders of magnitude.
                loss=[sum(cost(a+i*x) for i in range(3)) for a in start]
                for f,g in ((1.,1.),(.01,.001),(1e-9,1e-7)):
                    damage=(loss[0]+loss[1]+loss[4]+loss[5]+loss[6]
                            +f*loss[2]+g*loss[3])
                    norm=sum(map(cost,(x,b,w0,y,p,r)))+f*cost(s)+g*cost(u)
                    assert 0<norm<=100*damage
                    count["weighted chord bounds"]+=1
    for k,v in count.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    check()
