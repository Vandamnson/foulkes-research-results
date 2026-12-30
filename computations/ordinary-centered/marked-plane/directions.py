"""Compare the two directions in Section 7 with direct transfer extraction."""
from plane import evaluate
from math import factorial


def test(b):
    t=b-1
    x=[1,1,-1]+[0]*(b-3)
    z=[(1,0),(0,1),(1,1)]+[(1,0)]*(b-3)
    p=evaluate(z,x,(1,0),[(t,)])[0]
    scale=(-1)**t*factorial(b)//b
    assert p*2==scale*(2*(b-1)+t)
    if b==4:
        print('b = 4, power-sum image =',p)
        return
    h=b-3
    z=[(1,0)]*3+[(0,1)]*h
    x=[1,1,-2,1,-1]+[0]*(h-2)
    power,elementary=evaluate(z,x,(1,0),[(t,),'elementary'])
    eh=-2
    uh=2+(-2)**h
    vh=2+(-2)**(h-3)
    prediction=-2*((h+2)*uh+h*(h+1)*eh*vh)
    if h==3:
        prediction+=12*eh
    assert power==0 and elementary==prediction!=0
    print('b =',b,'power-sum image =',p,'two-block values =',power,elementary)


if __name__=='__main__':
    for b in range(4,14,2):
        test(b)
