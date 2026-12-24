"""Slack in the exponents. No assertion about an onset for a."""
from fractions import Fraction as Q
from math import factorial
assert __debug__


def main():
    # exp(5/2)>10, and strict slack in the displayed bounds for k.
    assert sum(Q(5,2)**i/factorial(i) for i in range(7))>10
    assert 96*Q(5,2)==240 and 48*Q(5,2)==120
    assert 2*Q(95,100)>Q(9,5)
    sigma=Q(1,40)
    eta=sigma/10**32
    theta=sigma/10**40
    assert theta>2*sigma/10**48 and eta==10**8*theta
    assert 10**60*theta/sigma==10**20
    assert 1-2*sigma>Q(81,100)+theta
    assert 1-eta>Q(81,100)+theta
    assert Q(1,1000)+Q(1,100)<Q(1,80)
    assert Q(1,3)+Q(2,8)<1
    assert 2*(Q(1,8)-Q(1,80))>Q(1,5)>Q(1,6)>Q(1,10)
    print("cutoff, corner and character inequalities",10)
    # Homogeneous strict inequalities or monotone affine tests at maximal sigma.
    choices=[sigma/10**v for v in (6,12,18)]
    for i,d in enumerate(choices):
        assert i==0 or choices[i-1]>10**5*d
        gaps=[
            d-10**13*eta, sigma/1000-7*eta, sigma/10-10001*d-eta,
            1-5*eta-9000*d, 10**5*d-2*1100*d-8000*d,
            1-3*d-Q(81,100), 1-2*d-Q(81,100),
            9*d-(3*d+2*d+5*theta), 4900*d-10*d-100*d,
            1-10*d-2*40*d-310*d, 180*d-8*theta,
            Q(9,100)-Q(8,100)-9*d, Q(7,100)-310*d,
            Q(9,20)-10*d-Q(2,5), Q(1,5)-10*d-310*d,
            50*d-9*d-10*d-2*theta, 60*d-50*d-2*theta,
            Q(2,5)-60*d-4*theta, Q(1,5)-9*d-2*theta,
            Q(2,5)-45*d-2*theta, 1-10*d-8*theta,
            1-Q(6,5)*(1-d), # negative for the normalized gamma cubic error
        ]
        assert gaps.pop()<0
        assert min(gaps)>0
        print("d=sigma /",int(sigma/d),"scale checks",len(gaps)+1)


if __name__=="__main__":
    main()
