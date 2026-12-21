"""Test the final common extraction on entire spaces defined by monomial bounds."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"transfer-jets"))
from extraction import check
from cost import D
assert __debug__


if __name__=="__main__":
    total=0
    for L,g,ds,w,k in ((1,1,(6,7,8),2,2),(1,1,(9,10,9),2,3),
                       (1,2,(8,9),3,2),(2,1,(12,13,12),2,2),
                       (2,2,(16,17),2,2),(3,1,(20,21),2,2)):
        q=g+D(L,g)
        total+=check(ds,w,k,q,0)
    print("total independent columns",total)
