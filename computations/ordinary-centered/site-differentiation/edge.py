"""Check the final ordinary comparison on its upper boundary."""
from itertools import combinations_with_replacement
from steps import mult,centered,pleth

assert __debug__

def run(a,maxrows):
    count=strict=outside=0
    for q in range(2,(a+1)//2+1):
        B=2*a+2-2*q
        for r in range(1,min(a-2,maxrows)+1):
            for lower in combinations_with_replacement(range(1,q+1),r-1):
                nu=(q,)+lower[::-1]
                tail=(B,)+nu
                S=T=mult(a,a,tail)
                for b in range(a+1,B+1):
                    U,V=mult(a,b,tail),mult(b,a,tail)
                    assert V>=U and V-T>=U-S==centered(a-1,B-b,nu)
                    strict+=int(V>U)
                    count+=1
                    outside+=int(B+q+(nu[1:2] or (0,))[0]>a+2*r)
                    S,T=U,V
    print('a',a,'height <=',maxrows+2,'steps',count,'strict',strict,
          'outside three-row-sum condition',outside,flush=True)

if __name__=='__main__':
    for a in range(4,10):
        run(a,a-2 if a<=7 else 2)
        pleth.cache_clear()
    for a,b,q,nu in [(8,9,3,(3,3)),(9,10,3,(3,2,1)),(10,11,4,(4,4))]:
        B=2*a+2-2*q
        assert B+q+nu[1]>a+2*len(nu)
        tail=(B,)+nu
        A=a*b-sum(tail)
        S,T=mult(a,b,tail),mult(b,a,tail)
        assert T>S>0
        print((a,b),(A,)+tail,'S',S,'T',T,flush=True)
