"""Lower estimates on central intervals, all arithmetic rational."""
from fractions import Fraction as F
from math import comb, factorial


def negative(n, c):
    b = F(157,100)
    a = n*c/6
    v = 2*a*b
    exp_lower = sum((a*b*b)**i/factorial(i) for i in range(15))
    moment = (b*b/v**2 + 4*b/v**3 + 6/v**4)/exp_lower
    return n**3*moment**2


if __name__ == "__main__":
    assert F(3141,1000) - F(32,6*258**2) > F(157,50)
    assert F(2,3)*F(99,100)*F(8,9) > F(1,2)
    assert negative(8,F(9,10)) < F(19,50)**2
    assert negative(9,F(9,10)) < F(6,25)**2
    assert negative(25,F(49,100)) < F(2,25)**2
    assert F(1,2)-F(6,25)-F(1,30) > 0
    assert F(1,2)-F(19,50)/F(157,100)-F(3,20) > 0
    print("Principal interval exceeds 1/2 before the negative parts")
    print("Negative bounds 6/25 for Gaussians and (19/50)/(157/100) for adjacent differences")
    main = F(99,100)*sum(F(-1,30)**i * comb(5,i)
                 * (F(4**(3+2*i),3+2*i)-F(4**(5+2*i),120*(5+2*i))) for i in range(6))
    assert main > 4
    print("Principal lower bound for the product exceeds 4")
