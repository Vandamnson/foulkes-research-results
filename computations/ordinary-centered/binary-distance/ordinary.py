"""Direct capped Weyl coefficients on shapes outside the profile criterion."""
from criterion import test,parameters
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base/"binary-incidence"))
from two_sites import actual
assert __debug__


def main():
    print("L q a b B S T difference source_cap_loss target_cap_loss")
    for L,q,a,b,B in [(12,9,14,15,18),(12,10,18,19,20),
                      (13,11,19,20,24),(13,11,22,24,27),
                      (14,12,20,22,25),(15,11,21,22,40),
                      (15,13,21,24,26),(16,12,22,23,40)]:
        nu = (q,4,3)+(2,)*(L-5)
        assert test(a,nu,B) and B>b and 2*B>(L-q)**2
        assert B+q+4<3*(a+1)
        S = actual(a,b,(B,)+nu)
        T = actual(b,a,(B,)+nu)
        assert 0<S[-1]<=T[-1] and S[0]>S[-1] and T[0]>T[-1]
        print(L,q,a,b,B,S[-1],T[-1],T[-1]-S[-1],S[0]-S[-1],T[0]-T[-1],flush=True)


if __name__=="__main__":
    main()
