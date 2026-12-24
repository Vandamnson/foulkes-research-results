"""Rational arithmetic on the power inequalities in the proof."""
from fractions import Fraction as Q
assert __debug__


def check():
    s=Q(1,10**7)
    e=s/10**22
    u=100*s
    b=2*s
    assert e>Q(1,10**30)
    assert Q(122,1000)<1
    assert Q(1,4)+Q(1,2)<Q(8,10)
    assert 1-Q(1,4)+Q(1,100)<Q(8,10)
    assert 3*s<Q(1,100)
    print("count, gap and hook inequalities",5)
    for i in [6,12,18]:
        d=s/10**i
        conditions={
            "sizes":[1-s-e-b,1-s-Q(81,100)-b,Q(19,100)-b,1-b-s,
                     3*s-b,1-b-100*d],
            "moments":[d/2-e,10*s-e-8*s,5*s-4*s-e,1-s-3*s-e-19000*d,
                      1-300*d-Q(8,10),1-300*d-Q(6,10),
                      300*d-(101*d+e),300*d-201*d,100*d-e,1-2*d-12*s-200*d,
                      1-4800*d-4*s-7*s-3*d],
            "weights":[20*d/2-d-d/2,5000*d-6*d-20*d,4800*d-4700*d-6*d,
                      4700*d-d-300*d,4700*d-4*d-6*d-300*d,
                      10*s-b-300*d,8*s-6*d-2*b-2*s,9*s-3*b-6*d],
            "lists":[10*s-4*b,1-8*s-80*u-310*u,180*u-8*b,
                     Q(7,100)-310*u,Q(9,100)-Q(8,100)-10*s,
                     Q(9,20)-8*s-Q(2,5),1-8*s-8*b,Q(1,5)-8*s-310*u,
                     50*u-18*s-b,60*u-50*u-Q(3,2)*b,Q(2,5)-60*u-4*b,
                     Q(1,5)-10*s-Q(3,2)*b,Q(2,5)-45*u]
        }
        for k,v in conditions.items():
            assert min(v)>0,(k,v)
        print(i, *[f"{k}={len(v)}" for k,v in conditions.items()])


if __name__=="__main__":
    check()
