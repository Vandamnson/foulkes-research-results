"""Recheck the short binary lists by the compact-group integral and a second elimination."""
from variation import rotation,convolution,proj,comb
from local import out,lists
from math import gcd


def full_rank(matrix):
    # Integer elimination without choosing a modulus.
    A=list(matrix)
    for _ in range(len(A[0])):
        r=next((i for i,z in enumerate(A) if z[0]),None)
        if r is None:return False
        p=A.pop(r)
        for i,q in enumerate(A):
            v=[p[0]*y-q[0]*x for x,y in zip(p[1:],q[1:])]
            g=gcd(*v) or 1
            A[i]=[x//g for x in v]
    return True


def scalar(O,n):
    z=tuple(sorted((d,h,d) for d,h in O))
    assert sum(x for x,y,j in z)==n
    return rotation(z)>0


def check(b,t):
    n=b//2-1
    tested=full=0
    for O,a,z,g in out(b,t):
        m=b+t-sum(y for x,y in O)
        D=b-1-sum(x for x,y in O)
        H=m-t-1
        # Cross-check both signs on every exceptional outside word and
        # a deterministic sample of the other words.
        if not(z and (a or g)) or (sum(i*y*y for i,(x,y) in enumerate(O))%157==0):
            assert scalar(O+((D,H),),b-1)==a
            assert scalar(O+((D-1,H-1),),b-2)==z
        if z and (a or g):continue
        r=2-sum(x==3 for x,y in O)
        d=(2,)*(t+2-r)+(3,)*r
        assert sum(d)==D+1 and len(O)+len(d)==n
        for h in lists(d,m):
            p=d+tuple(x for x,y in O)
            v=h+tuple(y for x,y in O)
            words=[]
            for i in range(t+2):
                words.append(tuple((x-int(i==j),y-int(j<t+2)+int(i==j))
                                   for j,(x,y) in enumerate(zip(p,v))))
            # Unknowns here are the signed g-coordinates.
            A=[list(h)]
            for w in words:
                row=[]
                for i,u in enumerate(words):
                    C=tuple(sorted((x,y,j) for (x,y),(j,k) in zip(u,w)))
                    row.append(d[i]*rotation(C))
                A.append(row)
            tested+=1
            if full_rank(A):full+=1
            else:
                assert (b,t)==(18,3) and (3,14) in O
                assert all(y==1 for y in h)
    assert tested-full==2*int((b,t)==(18,3))
    for c in (convolution,rotation,proj):c.cache_clear()
    return tested,full


if __name__=='__main__':
    for b in range(18,38,2):
        answers=[check(b,t) for t in (1,2,3)]
        print('b',b,'integer ranks',sum(x for x,y in answers),'full',sum(y for x,y in answers))
