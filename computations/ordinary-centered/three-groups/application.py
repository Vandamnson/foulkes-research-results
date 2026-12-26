"""Profile substitutions, alternating edges, and checks at the threshold N=5."""
from torus import base
from runpy import run_path
split=run_path(str(base/'split-quadratic'/'split.py'))


def check(t,d):
    K=t-d
    L=2+2*t+K+3*(t+2)+4
    p=t+2
    even=44*L-K
    odd=8*K+(10 if d==0 else 18)
    assert 12<=L<=30 and even==528+263*t-43*d and odd==8*t+10
    for b in (even+(even%2),1318):
        J=b+K
        B=J-b+2*p-2
        assert J>=44*L and b>=43*L
        assert p+B<L and 2*B+t+2*(p-2)<=2*L
        assert b>=2*p and J<=2*(b-p) and J<=2*(b-1)
        assert b-J//2-2>=4*t
        assert 7*L-5>6*L+3
    print('t last',t,d,'L',L,'even minimum',even+even%2,'odd minimum',odd+1)


def lists(a):
    count=test=0
    for h in split['strict'](a,a-5):
        split['grouping'](h)
        count+=1
        if h[0]==a-5:
            assert split['evaluate'](h)
            test+=1
    print('a',a,'edge groups',count,'boundary functional tests',test)


if __name__=='__main__':
    for t in range(1,4):
        for d in range(2): check(t,d)
    for a in (25,27,31,35,41):lists(a)
