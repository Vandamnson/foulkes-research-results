"""Finite sanity checks of parabolic shuffle lengths, slot bounds, and mixed profiles."""
from itertools import combinations


def cases():
    # Sweep small widths, deficits and numbers of top and bottom rows.
    for r in (2,4,6):
        for h in range(5):
            for w in range(3):
                for z in (max(1,h),h+2):
                    t=z*w
                    for missing in (0,1,2,3):
                        for last in range(1,r):
                            D=missing*(r-last)
                            a=(1+h)*r+2*w+t+D+2*(r==2)
                            if a-h<4 or a-h-2<z+missing:continue
                            tail=(r+w,)*z+(r,)*(a-h-2-z-missing)+(last,)*missing
                            yield a,h,r,t,D,tail


def check_shuffle(a,h,tail):
    L=a-h
    for x,y in combinations(range(1,L+1),2):
        v=x+y-3
        if v==0 or v>=a:continue
        indices=[i for i in range(1,L+1) if i!=x and i!=y]
        # A possible highest weight must have the following entries at these indices.
        g=[value+idx-i for i,(idx,value) in enumerate(zip(indices,tail),3)]
        possible=all(t>=0 for t in g) and all(
            t-u>=0 for i,j,t,u in zip(indices,indices[1:],g,g[1:]))
        if possible:
            need=max((i for i,x in zip(indices,g) if x),default=0)
            # j >= v+1. Even at the largest s the length bound must fail.
            assert need>a-(v+1),(a,h,tail,x,y,v,g)
    return 1


def check_bounds(a,h,r,t,D,tail):
    L=a-h
    w=tail[0]-r
    num=0
    for s in range(L,a+1):
        M=D+(s-L)*r
        c=r+2*w+t+M
        assert c<=a-2*(a-s)
        for j in range(s-L+1):
            for i in range(2*(s-j-2)+1):
                maxe=2*w+t+i
                maxf=M-j*r
                l=c+i-r
                assert maxe<=l
                if s>l+1:
                    assert s-j-maxe-maxf>s-l-1
                num+=1
    return num


if __name__=='__main__':
    shuffles=profiles=0
    for args in cases():
        a,h,r,t,D,tail=args
        shuffles+=check_shuffle(a,h,tail)
        profiles+=check_bounds(*args)
    print('mixed threshold partitions checked by all two-block shuffles',shuffles)
    print('outer and inner Koszul indices checked',profiles)

