"""Check the new range by a full Weyl alternant, independently of the proof."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"polarized-quotient"))
from mixed import coefficient, mixed


def check(i,j,mu):
    a,b = j,i
    m,w,v = mu[:3]
    h = len(mu)+1
    k = m+w-a-h
    assert h<=a and w<=h and 0<k and h-v>=5*k and w-v>=3*k
    source,target = coefficient(j,i,mu),coefficient(i,j,mu)
    paid,built = mixed(j,i,mu),mixed(i,j,mu)
    assert target>=source and built>=paid>=0
    print("sides",a,b,"tail",mu,"source",source,"target",target,
          "B(j,i)",paid,"B(i,j)",built,flush=True)


if __name__ == "__main__":
    for w in (5,6,7):
        for ones in range(5):
            check(8,7,(15-w,w)+(2,)*(4-ones)+(1,)*ones)
