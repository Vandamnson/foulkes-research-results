"""Independent first-difference calculation for the broad rank-two deficit."""
import runpy
from pathlib import Path
from check_newton_tail import plus, mul, neg, B
from check_third_hook import project

def check():
    p=runpy.run_path(str(Path(__file__).with_name('newton-nine.py')))
    seq=[plus(p['layers'](M)[9],neg(mul(B(M-10),p['transfer'](11,M))))
         for M in range(26,30)]
    P=project(2,seq)
    assert max(P[-2])<0 and min(P[0].values())>=0
    assert all(u%2==1 for v in P.values() for u in v)
    # delta = length-2M. The pole at 2 carries exponent offset 2(M-26).
    def edge(delta):
        e=51+delta
        return sum(c for i,c in P[2].items() if i>=e and (i-e)%4==0)
    def center(l):
        return sum(c for i,c in P[0].items() if i>=l-1 and (i-l+1)%2==0)
    assert max(P[2])==93 and min(P[2])==23
    assert min(edge(q) for q in range(-32,44,2))==-12
    assert [edge(q) for q in range(42,18,-2)]==[1,1,-2,-2,-5,-4,-6,-5,-6,-6,-8,-9]
    assert [center(l) for l in (2,4,6,8)]==[10,8,6,6]
    assert max(P[0])==23
    print('Rank-two first differences at length 2M+delta')
    print('delta 42 down to 20', [edge(q) for q in range(42,18,-2)])
    print('Plateau',edge(-28),edge(-30),'and low corrections',[center(l) for l in (2,4,6,8)])

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Use assertions')
    check()
