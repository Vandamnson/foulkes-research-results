"""All-height checks on the new ordinary boundary and selected points beyond it."""
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'site-differentiation'))
from steps import mult,centered,pleth

assert __debug__

def run(a,rows):
    n=positive=eq=0
    for q in range(2,(a+2)//2+1):
        B=2*a+3-2*q
        for l in range(1,rows+1):
            for lower in combinations_with_replacement(range(1,q+1),l-1):
                nu=(q,)+lower[::-1]
                S=T=mult(a,a,tail:=(B,)+nu)
                for b in range(a+1,B+1):
                    U,V=mult(a,b,tail),mult(b,a,tail)
                    assert V>=U
                    if b>a+1:
                        assert V-T>=U-S==centered(a-1,B-b,nu)
                    n+=1
                    positive+=int(U>0)
                    eq+=int(U==V)
                    S,T=U,V
    print('a',a,'max height',rows+2,'steps',n,'positive source',positive,'equal',eq,flush=True)

if __name__=='__main__':
    for a in range(4,10):
        run(a,a-2 if a<=7 else 2)
        pleth.cache_clear()
    for a,x,nu in [(7,0,(5,)),(7,2,(4,)),(8,1,(5,)),(9,2,(5,)),(10,3,(5,1))]:
        q=nu[0]
        b=a+1
        B=b+x
        s=x+q
        j=B+2*q-2*a-3
        k=q-j
        w=2*j+sum(min(j,z) for z in nu)
        assert s<=a-1 and j>=1 and x+sum(nu)+j<k*(s-w)
        tail=(B,)+nu
        S,T=mult(a,b,tail),mult(b,a,tail)
        jS=S-mult(a,a,tail)
        jT=T-mult(a,a,tail)
        assert jT>=jS==centered(a-1,x,nu)
        print(a,b,(a*b-sum(tail),)+tail,'S T',S,T,'JS JT',jS,jT,flush=True)
        pleth.cache_clear()
