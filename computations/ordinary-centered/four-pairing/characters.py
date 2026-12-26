"""Compare with direct multisets and check the first even family member."""
from runpy import run_path
from pathlib import Path
p=Path(__file__).resolve().parents[1]/"consecutive-window"/"ordinary.py"
fns=run_path(str(p))


if __name__=="__main__":
    for lam in [(9,8,7,6),(9,8,8,5),(9,9,7,5),(8,8,8,6),(9,9,6,6),
                (10,10,5,5),(10,9,6,5),(9,8,8,4,1)]:
        fns["check"](5,6,lam)
    # At v=2 both alphabets are still small at the odd reference.
    coef=fns["multiplicity"]
    x=(4,4,3,3)
    S=coef(7,x,(7,),1)
    T=coef(8,x,(7,7),0)
    assert S==2 and T>=S
    print("v=2 shifted ordinary coefficients, a=7 b=8",S,T)
