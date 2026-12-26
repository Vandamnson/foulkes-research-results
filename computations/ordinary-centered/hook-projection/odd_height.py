"""Small odd a in the proof with four or more exact rows."""
from outside import *


def check(a,N):
    m,r=divmod(a,N)
    d=(m,)*(N-r)+(m+1,)*r
    if min(r,N-r)<2:
        v=Counter(d).most_common(1)[0][0]
        i=d.index(v)
        d=tuple(sorted(d[:i]+(v-1,v+1)+d[i+2:]))
    assert sum(d)==a and min(d)>=max(d)-2 and max(d)>=3
    assert 3*d[-1]+d[-2]<=a
    if 4*d[-1]<=a:return
    count=pos=0
    for h in run_path(str(base/'three-groups'/'torus.py'))['lists'](d,a):
        p=diagonal(tuple(zip(d,h)),a)
        assert p>=0 and (p>0)==(d!=h and max(map(sum,zip(d,h)))<=a)
        count+=1
        pos+=p>0
    print('a N',a,N,'d',d,'words',count,'positive',pos)


if __name__=='__main__':
    for a in range(13,24,2):
        for N in range(5,a//2+1):
            check(a,N)
