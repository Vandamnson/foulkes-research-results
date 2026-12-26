"""Evaluate S, T, the restricted value, the square and the allowable loss."""
from pathlib import Path
import sys
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'hook-projection'))
from small import coef,raw
from finite import horizontal


def example(b,delta,x,y):
    a=b-1
    d=2*((y[0]+1)//2)
    K=b-d
    beta=(b-delta,)+y
    assert sum(x)==sum(beta) and len(x)+len(beta)<=K
    assert b>=sum(y)+2*d+2*max(5,len(y)+2)-1
    value=coef(K,x,beta)
    S=coef(a,x,beta)
    C=coef(b,x,beta)
    L=0 if delta else sum(coef(K-1,z,y) for z in horizontal(x,b))
    print('b delta K',b,delta,K,'alpha gamma',x,y,'value S C L',value,S,C,L)
    T=coef(b,x,(b,)+beta)
    assert L<=value<=S<=T and C>=S+L
    print('target',T,'source dimensions lost by value alone',S-value)
    raw.cache_clear()


if __name__=='__main__':
    example(16,0,(16,2),(2,))
    example(18,0,(18,2),(2,))
    example(22,0,(25,),(3,))
    example(22,1,(24,),(3,))
    example(24,0,(28,),(2,2))
    example(24,0,(24,4),(4,))
