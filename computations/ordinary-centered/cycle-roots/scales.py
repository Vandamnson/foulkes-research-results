"""Rational checks on the displayed exponent margins. No claim of a numerical onset."""
from fractions import Fraction as Q
assert __debug__


def check():
    sigma=Q(1,10**5)
    theta=sigma/10**25
    eta=sigma/10**22
    assert theta*1000==eta
    assert 1/Q(10**31)<theta
    assert Q(1,10**32)<theta
    assert Q(1,10**60)<Q(1,10**32)/10**25
    assert 1-2*sigma>Q(81,100)+2*theta
    print("cutoff and two choices of exponent",5)
    choices=[sigma/10**j for j in (6,12,18)]
    for i,d in enumerate(choices):
        assert i==0 or 10**5*d<choices[i-1]
        assert d>=10**4*eta
        # For l>=2, test minimal l and the slope separately.
        gaps={
          "coarse": [sigma/2-20000*d, sigma/2-130000*d,
                     sigma-120000*d, 10000*d-403*d,
                     (20000-2*201-1-17000)*d, (20000-3*201-2-17000)*d,
                     (100000-2*201-1-17000)*d],
          "cycles":[1-12*sigma-eta-d,1-10*sigma-100000*d-eta,
                    sigma-2*d-2*20000*d, (20000-2*201-19000)*d,
                    1-sigma-eta-2*theta-19000*d,
                    sigma/2-2*theta-eta,10*sigma-eta-9*sigma],
          "moments":[sigma/2-2*theta-d,1-d-Q(81,100)-eta,100*d-eta,
                     15000*d-201*d, sigma/2-300*d,1-300*d-2*sigma,
                     Q(6,5)*(1-d)-1,1-d-4*sigma-200*d,
                     1-4900*d-2*sigma-3*sigma-3*d],
          "directions":[100*d-2*theta,119*d-104*d-2*d-5*theta,
                        19*d-4*d-5*theta,4900*d-120*d-1800*d,
                        100*d-5*d-20*d-2*theta,
                        900*d-300*d-5*d-20*d-2*theta,
                        3*sigma-2*sigma-120*d-4*theta],
          "integrals":[1-83*sigma-310*sigma,180*sigma-8*theta,
                       Q(9,100)-Q(8,100)-12*d,Q(7,100)-310*sigma,
                       Q(9,20)-3*sigma-Q(2,5),Q(1,5)-3*sigma-310*sigma,
                       47*sigma-12*d-2*theta,60*sigma-50*sigma-2*theta,
                       Q(2,5)-60*sigma-4*theta,Q(1,5)-12*d-2*theta,
                       Q(2,5)-45*sigma-2*theta,1-3*sigma-8*theta]
        }
        assert all(min(terms)>0 for terms in gaps.values())
        print("sigma/d",int(sigma/d),*(f"{k}={len(v)}" for k,v in gaps.items()))


if __name__=="__main__":
    check()
