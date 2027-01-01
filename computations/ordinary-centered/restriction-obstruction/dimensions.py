"""Compute both ordinary multiplicities and the unrestricted dimensions."""
from pathlib import Path
from runpy import run_path

assert __debug__
pleth = run_path(str(Path(__file__).resolve().parents[1]/"linear-output"/"characters.py"))["pleth"]


def example(H, q, g):
    J = H+g
    a = H+q
    b = a+g
    tail = (q+2*J,)+(q,)*(H-1)

    def value(n,c):
        part = (n*c-sum(tail),)+tail
        return pleth(n,c,part,False)

    S,T = value(a,b),value(b,a)
    Ua,Ub = value(a,tail[0]),value(b,tail[0])
    assert 0<S<=T and S<=Ua and T<=Ub
    print(a,b,(a*b-sum(tail),)+tail,S,T,Ua,Ub,flush=True)


if __name__=="__main__":
    print("a b partition S T U_a U_b")
    for H, q, g in [(3,2,1),(3,2,2),(3,2,3),(4,2,1),(3,4,1),(3,4,2)]:
        example(H,q,g)
