"""Test full-height labels with two unequal or three tied intermediate parts."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'signed-integral'))
from endpoints import pair,rank3,direct
assert __debug__


def run():
    total=strict=pos=directs=0
    print('a   c   upper parts                  S                     T')
    for a in (5,6,8,10,12,14,16):
        b=a+1
        for case,c in [(3,1),(3,2),(4,1)]:
            if case==3:
                s=max(c+1,round(.14*b*a**.9))
                t=max(c+1,round(.14*b*a**.6))
                top=(a*(b-c)-(s-c)-(t-c),s-c,t-c)
                rows=tuple(i+c for i in top)
                S=rank3(a,a,c,top)
                T=rank3(a,b,c,top)
            else:
                t=max(2,round(.24*b*a**.5))
                rows,S,T=pair(a,(t,t,t))
            label=rows+(c,)*(a-case)
            assert sum(label)==a*b and all(i>=j for i,j in zip(label,label[1:]))
            assert T>=S>=0
            if a==5:
                assert S==direct(a,b,label) and T==direct(b,a,label)
                directs+=2
            total+=1
            pos+=int(S>0)
            strict+=int(S<T)
            print('%2d  %d  %18s   %16d    %18d'%(a,c,rows,S,T))
    print('Comparisons:',total,'positive sources:',pos,'strict inequalities:',strict)
    print('Independent unshifted endpoints:',directs)


if __name__=='__main__':
    run()
