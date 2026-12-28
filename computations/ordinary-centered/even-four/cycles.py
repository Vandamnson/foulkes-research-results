"""Cross-check the small ordinary comparisons by cycle traces."""
from signs import *
import involution
from full import ordinary

def cycle(n,c,w):
    nu=(4,)+(2,)*w
    a=ordinary(n,c,nu)
    assert a==involution.direct(n,c,nu)
    return a

if __name__=="__main__":
    for w in (1,2):
        for b in (7,9):
            a=cycle(b,6,w)
            z=cycle(6,b,w)
            v=add(a,z,-1)
            check(v)
            print("w",w,"orders",6,b,"scalar gain",hw(v).get(0,0),"dimension gain",sum(v))
    for w in range(1,5):
        assert hw(cycle(w+4,3,w))=={w:1}
    print("degree three through four twos")
