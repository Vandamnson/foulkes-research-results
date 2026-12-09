"""Additional exact checks for the parameter cells and bounds in eight_uniform."""
from itertools import permutations
from math import prod
from fractions import Fraction as F
from eight_uniform import cells, poly, g, group, D0, sides, identity


def det(rows):
    return sum((-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))*
               prod(rows[i][p[i]] for i in range(3)) for p in permutations(range(3)))


def volume():
    v=F(0)
    count=0
    for vs in cells(55):
        pts=[]
        for a,d,h,w in vs:
            assert a>0 and 0<=d<=12*a and 0<=h<=2*(a+d)
            assert 0<=55*w<=a and 23*w<=d
            pts.append((F(d,a),F(h,a),F(w,a)))
        mat=[[c-b for b,c in zip(pts[0],p)] for p in pts[1:]]
        z=abs(det(mat))
        assert z>0
        v+=z/6
        count+=1
    x=F(23,55)
    # Integral (2+2r)*min(r/23,1/55) over 0..12.
    want=(x*x+2*x**3/3)/23+(168-2*x-x*x)/55
    assert v==want
    print('Normalized volume of',count,'tetrahedra equals',str(v),flush=True)


def bounds():
    checks=0
    for e in (1,3):
        for i,v in group(e):
            if (i,v) not in [(3,4),(3,2),(2,4)]:
                assert 2*i<=4 and v<=4
            lo=poly(e,i,v,False)
            hi=poly(e,i,v,True)
            def gap(z,L):
                return D0*32*g(e,i,v,z)-sum(c*z**k for k,c in enumerate(L))
            assert all(gap(z,lo)>=0 for z in range(-28+v%2,1,2))
            assert all(gap(z,hi)>=0 for z in range(v%2,72,2))
            for z0 in range(72+v%2,192,2):
                row=[gap(z0+120*j,hi) for j in range(6)]
                while row:
                    assert row[0]>=0
                    row=[y-x for x,y in zip(row,row[1:])]
                checks+=1
    print(checks,'tail grids verified by direct difference of the envelope error',flush=True)


def extras():
    for d in (91,93):identity(d)
    for d in (105,107,109,111,113,115,181,183,635):
        V=sides(d)
        assert all(c>=0 for row in V.values() for c in row.values())
        assert max(V[2].values())<=9
    print('Two further identities and nine outer sign tests passed')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    volume()
    bounds()
    extras()
