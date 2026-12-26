"""Test the restriction lemma by the rank of a quotient of bihomogeneous polynomials."""
from itertools import combinations_with_replacement as words
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def check(z,q):
    multiples=[]
    if z*q:
        for u in words(range(4),z-1):
            for v in words(range(4),q-1):
                multiples.append({(tuple(sorted(u+(i,))),tuple(sorted(v+(i,)))):1 for i in range(4)})
    image=[{(u,v):1} for u in words(range(2),z) for v in words(range(4),q)]
    assert rank(multiples+image)==len(multiples)+len(image)
    assert len(image)==(z+1)*comb(q+3,3)
    # Weyl dimension for (z+q,q,q,0).
    assert comb(z+3,3)*comb(q+3,3)-len(multiples)==(z+1)*(z+2)*(z+q+3)*(q+2)*(q+1)//12
    # Using all four coordinates on both sides would lose injectivity.
    if z*q:
        assert len(multiples)>0
    return len(image)


if __name__=="__main__":
    for q in range(6):
        print("q",q,"restriction ranks z=0..5",*[check(z,q) for z in range(6)])
