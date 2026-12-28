"""All four leftover higher exterior indices and the two short twists."""
import sys
sys.path.insert(0,'../last-layer')
from early import negative,diff,hw,certificate,direct
assert __debug__

for X,i in ((5,3),(6,3),(7,3),(7,5)):
    mu=hw(diff(X,X+1,i))
    lower={2:4,6:5,8:1,10:7,0:-2,4:-1} if (X,i)==(7,3) else {2:-1,i*2-2:1,i*2+2:1,i*4:1}
    assert all(mu.get(j,0)>=lower.get(j,0) for j in set(mu)|set(lower))
    print("X",X,"i",i,"lower bound",sorted(lower.items()))
    if X==i+2:
        D=2*X+1
        assert negative(X,X+1,i)=={0:{2:1},2:{0:1}}
        assert certificate(D,X,i,4) is True
        for n in range(X+6-i,160,2):
            assert direct(D,X,i,n,4,[X])==0
        print("t",X,"B2 and B4 at 8,10,...,158 and by partial fractions from 160")
